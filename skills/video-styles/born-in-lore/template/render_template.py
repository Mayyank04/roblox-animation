import http.server
import os
import socketserver
import subprocess
import sys
import threading
import time
from playwright.sync_api import sync_playwright

TOTAL_FRAMES = 1416
HTML_FILE = "scene_template.html"
MIX_WAV = "mix.wav"
OUT_MP4 = "output.mp4"
OUT_SHEET = "sheet.jpg"

PREVIEW_FRAMES = [
    25,    # cut1: blurred Throne + green eyes
    58,    # TRANS: whip-pan Throne -> Forge
    91,    # cut2: Forge anvil clang + green eyes
    134,   # TRANS: amber flash Forge -> Magic
    168,   # cut3: decluttered Magic grimoire + 2 arcs
    208,   # TRANS: whip-pan Magic -> Armies
    224,   # cut4: Armies shockwave
    270,   # cut5: Gods Dutch tilt
    292,   # TRANS: mist dissolve Gods -> Throne
    350,   # cut6: Throne return
    424,   # cut7: Kings Kneel
    470,   # cut8: Empires Burn
    535,   # cut9: Rivals ECU (green eyes + soft key)
    598,   # cut10: VHS REW
    680,   # cut11: Baby Wagon
    742,   # cut12: No Mask
    778,   # cut13: No Castle
    808,   # cut14: No Army
    838,   # cut15: No Crown
    866,   # TRANS: dip-to-dark Wagon -> Camp
    960,   # cut16: blurred Camp + sharp Chibi
    1098,  # cut17: Chibi Glare
    1148,  # cut18: Chapter Card
    1186,  # cut19: Not Magic
    1350,  # cut21: Doom / LATVERIA payoff
]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port

def render_preview():
    os.makedirs("previews_v3", exist_ok=True)
    httpd, port = start_server()
    url = f"http://127.0.0.1:{port}/{HTML_FILE}"
    t0 = time.time()
    errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--use-gl=angle", "--use-angle=" + ("d3d11" if sys.platform=="win32" else ("metal" if sys.platform=="darwin" else "swiftshader")), "--enable-webgl"])
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))
        page.on("console", lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}") if msg.type == "error" else None)

        page.goto(url, wait_until="networkidle")
        loaded_fonts = page.evaluate("window.__ready")
        print("Loaded fonts:", loaded_fonts)

        for idx, f in enumerate(PREVIEW_FRAMES):
            page.evaluate(f"window.__renderFrame({f})")
            out_path = os.path.join("previews_v3", f"f{f:04d}.png")
            page.screenshot(path=out_path, type="png")
            seq_path = os.path.join("previews_v3", f"seq_{idx:02d}.png")
            with open(out_path, "rb") as src, open(seq_path, "wb") as dst:
                dst.write(src.read())

        browser.close()

    httpd.shutdown()
    if errors:
        print("JS/Console Errors:", errors)
    else:
        print("Zero JS/Console errors.")

    subprocess.run([
        "ffmpeg", "-y", "-framerate", "1", "-i", os.path.join("previews_v3", "seq_%02d.png"),
        "-vf", "scale=480:270,drawtext=fontfile='fonts/MontserratBold.ttf':text='%{eif\\:n\\:d}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.7,tile=5x5",
        "-frames:v", "1", "preview_v3_grid.jpg"
    ], check=True)
    for idx in range(len(PREVIEW_FRAMES)):
        sp = os.path.join("previews_v3", f"seq_{idx:02d}.png")
        if os.path.exists(sp):
            os.remove(sp)
    print(f"Previewed {len(PREVIEW_FRAMES)} frames in {time.time() - t0:.1f}s -> preview_v3_grid.jpg")

def render_full():
    httpd, port = start_server()
    url = f"http://127.0.0.1:{port}/{HTML_FILE}"
    t0 = time.time()
    errors = []

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "image2pipe", "-vcodec", "png", "-r", "30", "-i", "-",
        "-i", MIX_WAV,
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        OUT_MP4
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--use-gl=angle", "--use-angle=" + ("d3d11" if sys.platform=="win32" else ("metal" if sys.platform=="darwin" else "swiftshader")), "--enable-webgl"])
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))
        page.on("console", lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}") if msg.type == "error" else None)

        page.goto(url, wait_until="networkidle")
        loaded_fonts = page.evaluate("window.__ready")
        print("Loaded fonts:", loaded_fonts, flush=True)

        for frame in range(TOTAL_FRAMES):
            page.evaluate(f"window.__renderFrame({frame})")
            proc.stdin.write(page.screenshot(type="png"))
            if frame % 150 == 0 or frame == TOTAL_FRAMES - 1:
                elapsed = time.time() - t0
                fps = (frame + 1) / max(elapsed, 0.01)
                print(f"Frame {frame}/{TOTAL_FRAMES} ({elapsed:.1f}s, {fps:.2f} fps)", flush=True)

        browser.close()

    proc.stdin.close()
    ret = proc.wait()
    httpd.shutdown()
    if errors:
        print("JS/Console Errors:", errors, flush=True)
    if ret != 0:
        raise RuntimeError(f"FFmpeg exited with code {ret}")
    print(f"Rendered {OUT_MP4} in {time.time() - t0:.1f}s!", flush=True)

    subprocess.run([
        "ffmpeg", "-y", "-i", OUT_MP4,
        "-vf", "fps=1,scale=400:225,tile=6x8",
        "-frames:v", "1", OUT_SHEET
    ], check=True)
    print(f"Generated {OUT_SHEET}", flush=True)

if __name__ == "__main__":
    if "--preview" in sys.argv:
        render_preview()
    else:
        render_full()


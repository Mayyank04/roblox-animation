"""Rendering without freezing Blender, plus proof pictures Claude can look at.

    gb.render.peek(4.2)                 # viewport: jump to t=4.2 s, look through the shot camera (fast check)
    gb.render.proof()                   # one small still per shot -> //proof/sheet.jpg (+ shown in an Image Editor)
    gb.render.frames()                  # starts the full render in a BACKGROUND Blender (resumable)
    gb.render.status()                  # progress: frames done / total, last log line
    gb.render.final()                   # after gb.post.build(): writes //render/final.mp4 (background)
"""
import bpy, os, subprocess, sys, time
from .util import F

JOBS = {}


def _main_scene():
    return bpy.data.scenes.get("Scene") or [s for s in bpy.data.scenes if s.name != "GB_EDIT"][0]


def _blend_path():
    p = bpy.data.filepath
    if not p:
        raise RuntimeError("Save the .blend file first (File > Save As), then call this again.")
    bpy.ops.wm.save_mainfile()
    return p


def _camera_at(sc, frame):
    cam = sc.camera
    for m in sorted(sc.timeline_markers, key=lambda m: m.frame):
        if m.frame <= frame and m.camera:
            cam = m.camera
    return cam


def peek(t, shading="RENDERED"):
    """Set the time and make every 3D viewport look through the shot camera (then screenshot it)."""
    sc = _main_scene()
    f = int(round(F(t)))
    sc.frame_set(f)
    sc.camera = _camera_at(sc, f)
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == "VIEW_3D":
                sp = area.spaces.active
                sp.shading.type = shading
                sp.region_3d.view_perspective = "CAMERA"
                sp.overlay.show_overlays = False
    return "frame %d, camera %s" % (f, sc.camera.name if sc.camera else None)


def still(t, path, pct=50, samples=None):
    """Render one still at time t (blocking). Returns the file path."""
    sc = _main_scene()
    f = int(round(F(t)))
    sc.frame_set(f)
    sc.camera = _camera_at(sc, f)
    r = sc.render
    old = (r.resolution_percentage, r.filepath, r.image_settings.file_format, getattr(r.image_settings, "media_type", None))
    r.resolution_percentage = pct
    try:
        r.image_settings.media_type = "IMAGE"
    except Exception:
        pass
    r.image_settings.file_format = "JPEG"
    old_s = None
    if samples:
        if r.engine == "CYCLES":
            old_s = sc.cycles.samples
            sc.cycles.samples = samples
        else:
            old_s = sc.eevee.taa_render_samples
            sc.eevee.taa_render_samples = samples
    r.filepath = bpy.path.abspath(path)
    bpy.ops.render.render(write_still=True, scene=sc.name)
    r.resolution_percentage, r.filepath = old[0], old[1]
    try:
        if old[3]:
            r.image_settings.media_type = old[3]
    except Exception:
        pass
    r.image_settings.file_format = old[2]
    if old_s is not None:
        if r.engine == "CYCLES":
            sc.cycles.samples = old_s
        else:
            sc.eevee.taa_render_samples = old_s
    return bpy.path.abspath(path)


def proof(times=None, pct=30, samples=16, cols=5, show=True):
    """Render a small still per shot and tile them into //proof/sheet.jpg (numbered)."""
    import numpy as np
    from . import story
    times = times or story.proof_times()
    d = bpy.path.abspath("//proof")
    os.makedirs(d, exist_ok=True)
    paths = [still(t, os.path.join(d, "shot_%02d.jpg" % (i + 1)), pct, samples) for i, t in enumerate(times)]
    ims = [bpy.data.images.load(p, check_existing=False) for p in paths]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    sheet = np.ones((rows * h, cols * w, 4), np.float32)
    for i, im in enumerate(ims):
        px = np.array(im.pixels[:], np.float32).reshape(h, w, 4)
        r, c = divmod(i, cols)
        y0 = (rows - 1 - r) * h
        sheet[y0:y0 + h, c * w:(c + 1) * w] = px
        bpy.data.images.remove(im)
    out = bpy.data.images.get("GB_proof") or bpy.data.images.new("GB_proof", cols * w, rows * h)
    if tuple(out.size) != (cols * w, rows * h):
        out.scale(cols * w, rows * h)
    out.pixels.foreach_set(sheet.ravel())
    out.filepath_raw = os.path.join(d, "sheet.jpg")
    out.file_format = "JPEG"
    out.save()
    if show:
        show_image(out)
    return out.filepath_raw


def show_image(img):
    """Show an image in the largest non-3D area (Image Editor) so it can be screenshotted."""
    best = None
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type in ("IMAGE_EDITOR",):
                best = area
    if best is None:
        for win in bpy.context.window_manager.windows:
            for area in win.screen.areas:
                if area.type in ("PROPERTIES", "OUTLINER", "DOPESHEET_EDITOR", "TIMELINE", "NODE_EDITOR", "SEQUENCE_EDITOR", "VIEW_3D"):
                    if best is None or area.width * area.height > best.width * best.height:
                        best = area
    if best is None:
        return None
    best.type = "IMAGE_EDITOR"
    best.spaces.active.image = img
    return best


def _launch(scene_name, tag, extra=()):
    blend = _blend_path()
    logp = bpy.path.abspath("//render/%s.log" % tag)
    os.makedirs(os.path.dirname(logp), exist_ok=True)
    cmd = [bpy.app.binary_path, "-b", blend, "-S", scene_name] + list(extra) + ["-a"]
    flags = 0
    if sys.platform.startswith("win"):
        flags = 0x00000008 | 0x00000200   # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    lf = open(logp, "w")
    p = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, creationflags=flags) if flags else subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
    JOBS[tag] = {"pid": p.pid, "proc": p, "log": logp, "start": time.time()}
    return "started %s (pid %d). Check with gb.render.status('%s')" % (tag, p.pid, tag)


def frames(fmt="JPEG", quality=95):
    """Render every frame of the film to //render/frames/ in a background Blender. Resumable: frames that
    already exist are skipped, so after a crash just call frames() again."""
    sc = _main_scene()
    r = sc.render
    try:
        r.image_settings.media_type = "IMAGE"
    except Exception:
        pass
    r.image_settings.file_format = fmt
    if fmt == "JPEG":
        r.image_settings.quality = quality
    r.filepath = "//render/frames/f_"
    r.use_overwrite = False
    r.use_placeholder = True
    os.makedirs(bpy.path.abspath("//render/frames"), exist_ok=True)
    return _launch(sc.name, "frames")


def final():
    """Encode the finished Short from the GB_EDIT scene (frames + audio + captions) in the background."""
    if "GB_EDIT" not in bpy.data.scenes:
        raise RuntimeError("Run gb.post.build(...) first.")
    return _launch("GB_EDIT", "final")


def status(tag="frames"):
    sc = _main_scene()
    total = sc.frame_end - sc.frame_start + 1
    j = JOBS.get(tag)
    out = {"tag": tag}
    if tag == "frames":
        d = bpy.path.abspath("//render/frames")
        done = len([f for f in os.listdir(d) if os.path.getsize(os.path.join(d, f)) > 0]) if os.path.isdir(d) else 0
        out.update(done=done, total=total, percent=round(100 * done / max(total, 1), 1))
    if j:
        out["running"] = j["proc"].poll() is None
        out["minutes"] = round((time.time() - j["start"]) / 60, 1)
        try:
            with open(j["log"], "r", errors="ignore") as f:
                lines = [l.strip() for l in f.readlines() if l.strip()]
            out["last"] = lines[-1][:160] if lines else ""
            errs = [l for l in lines if "Error" in l or "Traceback" in l]
            if errs:
                out["errors"] = errs[-3:]
        except Exception:
            pass
        if out.get("running") and tag == "frames" and out.get("done"):
            rate = out["done"] / max(time.time() - j["start"], 1)
            out["eta_min"] = round((total - out["done"]) / max(rate, 1e-6) / 60, 1)
    if tag == "final":
        p = bpy.path.abspath("//render/final.mp4")
        out["file"] = p if os.path.exists(p) else None
    return out


def stop(tag="frames"):
    j = JOBS.get(tag)
    if j and j["proc"].poll() is None:
        j["proc"].terminate()
        return "stopped"
    return "not running"

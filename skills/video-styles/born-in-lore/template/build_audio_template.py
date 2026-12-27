import json
import subprocess
import wave
import numpy as np

SR = 48000
FPS = 30
DUR = 47.20
N = int(SR * DUR)
SHIFT_AFTER = 37.55
SHIFT_AMT = 1.40

# 1. Clean high-pass + gentle dynamic polish on user's real voiceover (PRESERVE whisper & roar dynamics!)
subprocess.run([
    "ffmpeg", "-y", "-i", "vo_user_v2.mp3",
    "-af", "highpass=f=70,acompressor=threshold=-24dB:ratio=2.0:attack=8:release=110",
    "-ar", str(SR), "-ac", "2", "-f", "s16le", "vo_user_v2_clean.pcm"
], check=True)
vo_raw = np.fromfile("vo_user_v2_clean.pcm", dtype=np.int16).reshape(-1, 2).astype(np.float32) / 32768.0

vo_track = np.zeros((N, 2), dtype=np.float32)
split_i = int(SHIFT_AFTER * SR)
tail_dest = int((SHIFT_AFTER + SHIFT_AMT) * SR)

# Copy part A untouched (0..37.55s)
vo_track[:split_i] = vo_raw[:split_i]
# Copy part B after exact Chapter Card gap (38.95s..46.49s)
tail_len = min(len(vo_raw) - split_i, N - tail_dest)
if tail_len > 0:
    vo_track[tail_dest:tail_dest + tail_len] = vo_raw[split_i:split_i + tail_len]

# Normalize active VO RMS cleanly so whisper stays audible and shouts don't clip
active = vo_track[np.abs(vo_track) > 0.008]
rms = float(np.sqrt(np.mean(active ** 2)))
vo_track *= (0.090 / max(rms, 1e-6))

# Exact cue map synced to user's waveform (NO cut-off words!)
def cue(s, e):
    return {"start_s": round(s, 4), "end_s": round(e, 4), "start_f": int(round(s * FPS)), "end_f": int(round(e * FPS))}

cues = {
    "s01_throne_open":  cue(0.00, 1.95),     # If you were born as Doctor Doom,
    "s02_forge":        cue(1.95, 4.45),     # you'd forge iron bare-handed.
    "s03_magic":        cue(4.45, 6.95),     # [whisper] Bend dark magic to your will.
    "s04_armies":       cue(6.95, 8.38),     # [angry] Crush armies.
    "s05_gods":         cue(8.38, 9.75),     # Topple gods.
    "s06_throne_steel": cue(9.75, 13.55),    # [majestic] Rule an entire nation from a throne of cold steel.
    "s07_kings":        cue(13.55, 14.90),   # Kings would kneel.
    "s08_empires":      cue(14.90, 16.48),   # Empires would burn.
    "s09_rivals":       cue(16.48, 19.45),   # [menacing] Every rival on Earth would tremble at your name.
    "VHS_REW":          cue(19.45, 20.4167), # Exact 29f VHS REW inside user's natural 1.32s pause!
    "s10_but_now":      cue(20.4167, 21.60), # But right now?
    "s11_baby_wagon":   cue(21.60, 24.30),   # You're a baby in a creaking wooden wagon.
    "s12_no_mask":      cue(24.30, 25.50),   # No iron mask.
    "s13_no_castle":    cue(25.50, 26.55),   # No castle.
    "s14_no_army":      cue(26.55, 27.48),   # No army.
    "s15_no_crown":     cue(27.48, 28.85),   # No crown.
    "s16_camp":         cue(28.85, 35.40),   # [sighs] Just freezing mountain wind, a dying campfire...
    "s17_deadliest":    cue(35.40, 37.40),   # And the deadliest weapon in your world?
    "CHAPTER_CARD":     cue(37.40, 39.1333), # Exact 52f Black Chapter Card!
    "s18_not_magic":    cue(39.1333, 40.00), # Not magic.
    "s19_not_steel":    cue(40.00, 41.20),   # Not steel.
    "s20_ambition":     cue(41.20, 44.65),   # [intense] Your own relentless, unbreakable ambition.
    "s21_welcome":      cue(44.65, 47.20),   # [proud] Welcome to Latveria.
}

with open("cues_v2.json", "w", encoding="utf-8") as f:
    json.dump({"fps": FPS, "duration": DUR, "total_frames": int(round(DUR * FPS)), "cues": cues}, f, indent=2)

# 2. Restrained Dark D-Minor Atmospheric Bed (smooth, spacious, ducks under whisper & wagon!)
t = np.linspace(0, DUR, N, endpoint=False).astype(np.float32)
bass = (
    0.48 * np.sin(2 * np.pi * 73.42 * t) +
    0.26 * np.sin(2 * np.pi * 110.0 * t + 0.4) +
    0.16 * np.sin(2 * np.pi * 146.83 * t) +
    0.09 * np.sin(2 * np.pi * 174.61 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.16 * t))
)
# Gentle low-passed pulse only in royal/power acts
pulse_env = np.zeros(N, dtype=np.float32)
for s, e, amp in [(0.0, 4.4, 0.25), (6.95, 19.3, 0.42), (41.2, 46.8, 0.46)]:
    i0, i1 = int(s * SR), int(e * SR)
    pulse_env[i0:i1] = amp
pulse = np.maximum(0.0, np.sin(2 * np.pi * 1.45 * t)) ** 2.2 * np.sin(2 * np.pi * 55.0 * t) * pulse_env

bed_gain = np.full(N, 0.032, dtype=np.float32) # ~+9 dB VO clarity!
# Duck under whisper & intimate wagon scenes, gently swell inside Chapter Card silence!
for s, e, g in [
    (4.45, 6.95, 0.018),   # whisper clarity
    (19.45, 20.42, 0.008), # VHS rewind clear
    (20.42, 29.00, 0.020), # intimate baby wagon
    (29.00, 35.40, 0.026), # cold camp
    (37.40, 39.13, 0.064), # +3.5 dB Chapter Card swell!
    (44.65, 47.20, 0.044), # majestic ending hold
]:
    i0, i1 = int(s * SR), int(e * SR)
    bed_gain[i0:i1] = g
# Smooth gain envelope (no abrupt jumps!)
win = int(0.18 * SR)
bed_gain = np.convolve(bed_gain, np.ones(win, dtype=np.float32) / win, mode="same")
# Gentle fade out final 0.55s
fade_n = int(0.55 * SR)
bed_gain[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)

bed_mono = (bass * 0.55 + pulse * 0.45) * bed_gain
bed = np.stack([bed_mono, bed_mono], axis=1)

# 3. Soft Set-Matched Ambience (subtle wind/fire texture — never muddy!)
rng = np.random.default_rng(2026)
noise = rng.standard_normal(N).astype(np.float32)
# Simple low-pass wind breeze
wind = np.convolve(noise, np.ones(120, dtype=np.float32) / 120, mode="same")
wind_env = np.zeros(N, dtype=np.float32)
wind_env[int(28.85 * SR):int(37.40 * SR)] = 0.055 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.28 * t[int(28.85 * SR):int(37.40 * SR)]))
wind_env = np.convolve(wind_env, np.ones(int(0.25 * SR), dtype=np.float32) / int(0.25 * SR), mode="same")
amb = np.stack([wind * wind_env, wind * wind_env * 0.92], axis=1)

# 4. SPACED, WEIGHTY HERO SFX ONLY (9 earned moments across 47.2s — zero spam!)
sfx = np.zeros((N, 2), dtype=np.float32)

def add_fx(start_s, sig, gain=1.0, pan=0.0):
    i0 = int(start_s * SR)
    ln = min(len(sig), N - i0)
    if i0 < 0 or ln <= 0:
        return
    l_g = gain * np.sqrt(0.5 * (1.0 - pan))
    r_g = gain * np.sqrt(0.5 * (1.0 + pan))
    sfx[i0:i0 + ln, 0] += sig[:ln] * l_g
    sfx[i0:i0 + ln, 1] += sig[:ln] * r_g

# (a) One heavy resonant blacksmith anvil strike inside Forge (at ~3.05s)
lt = np.arange(int(1.2 * SR), dtype=np.float32) / SR
anvil = (0.65 * np.sin(2 * np.pi * 880 * lt) * np.exp(-lt * 6.5) +
         0.40 * np.sin(2 * np.pi * 1790 * lt) * np.exp(-lt * 9.0) +
         0.25 * np.sin(2 * np.pi * 2650 * lt) * np.exp(-lt * 13.0) +
         0.20 * rng.standard_normal(len(lt)).astype(np.float32) * np.exp(-lt * 38.0))
add_fx(2.96, anvil, gain=0.22, pan=0.15)

# (b) Subtle shimmering arcane swell under whisper ("Bend dark magic...")
lt = np.arange(int(1.6 * SR), dtype=np.float32) / SR
arc = (np.sin(2 * np.pi * 220 * lt) + 0.5 * np.sin(2 * np.pi * 329.6 * lt)) * np.sin(np.pi * lt / 1.6) ** 1.6
add_fx(4.85, arc, gain=0.085, pan=0.0)

# (c) Deep shockwave boom (-2f before "Crush armies.")
lt = np.arange(int(0.95 * SR), dtype=np.float32) / SR
f_sw = np.linspace(115, 32, len(lt))
boom = np.sin(2 * np.pi * np.cumsum(f_sw) / SR) * np.exp(-lt * 4.2)
add_fx(7.08, boom, gain=0.30, pan=0.0)

# (d) Distant rolling thunder crack ("Topple gods.")
lt = np.arange(int(1.35 * SR), dtype=np.float32) / SR
th_noise = np.convolve(rng.standard_normal(len(lt)).astype(np.float32), np.ones(45) / 45, mode="same")
thunder = th_noise * np.exp(-lt * 2.8) * (1.0 - np.exp(-lt * 45.0))
add_fx(8.42, thunder, gain=0.26, pan=-0.1)

# (e) Clean soft VHS rewind whir (exact 29f = 0.967s inside natural pause!)
lt = np.arange(int(0.967 * SR), dtype=np.float32) / SR
vhs_whir = (0.35 * np.sin(2 * np.pi * (420 + 620 * lt) * lt) +
            0.22 * np.convolve(rng.standard_normal(len(lt)).astype(np.float32), np.ones(16) / 16, mode="same")) * np.sin(np.pi * lt / 0.967) ** 0.7
add_fx(19.45, vhs_whir, gain=0.11, pan=0.0)

# (f) 4 delicate crystalline hologram ticks ("No mask / castle / army / crown")
lt = np.arange(int(0.14 * SR), dtype=np.float32) / SR
for idx, ts in enumerate([24.44, 25.62, 26.64, 27.58]):
    freq = 920 + idx * 80
    pop = np.sin(2 * np.pi * freq * lt) * np.exp(-lt * 32.0)
    add_fx(ts, pop, gain=0.08, pan=(idx % 2 - 0.5) * 0.25)

# (g) One final epic climax impact boom (right before title payoff on "ambition" hit!)
lt = np.arange(int(2.2 * SR), dtype=np.float32) / SR
f_cl = np.linspace(125, 28, len(lt))
climax = (0.75 * np.sin(2 * np.pi * np.cumsum(f_cl) / SR) * np.exp(-lt * 2.1) +
          0.20 * np.sin(2 * np.pi * 146.83 * lt) * np.exp(-lt * 1.4))
add_fx(43.42, climax, gain=0.34, pan=0.0)

mix = vo_track + bed + amb + sfx
peak = float(np.max(np.abs(mix)))
if peak > 0.92:
    mix *= (0.92 / peak)

mix_i16 = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
with wave.open("mix_v2_raw.wav", "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(mix_i16.tobytes())

# Broadcast loudnorm -14.2 LUFS / -1.0 dBTP
subprocess.run([
    "ffmpeg", "-y", "-i", "mix_v2_raw.wav",
    "-af", "loudnorm=I=-14.2:TP=-1.0:LRA=9",
    "-ar", str(SR), "-ac", "2", "mix_v2.wav"
], check=True)

with wave.open("mix_v2.wav", "rb") as wf:
    frames = wf.getnframes()
    data = np.frombuffer(wf.readframes(frames), dtype=np.int16).astype(np.float32)
    print(f"mix_v2.wav: {frames / SR:.2f}s ({frames} samples), peak={int(np.max(np.abs(data)))}, rms={int(np.sqrt(np.mean(data**2)))}, NaN={np.isnan(data).any()}")
print("Saved cues_v2.json cleanly!")

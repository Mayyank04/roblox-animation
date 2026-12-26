"""Finishing inside Blender's Video Sequencer: rendered frames + voice-over + music (ducked) + sound
effects + word-by-word captions + flashes -> one MP4. Nothing to install, no uploads.

    gb.post.build(vo="C:/gigabyte/film/audio/vo.mp3", music="C:/gigabyte/film/audio/music.mp3",
                  sfx_dir="C:/gigabyte/sfx")        # uses the captions/cues of the last gb.story.run
    gb.render.final()                               # renders the GB_EDIT scene to //render/final.mp4
"""
import bpy, os
from .util import F, hexrgb
from . import story

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "InterDisplay-ExtraBold.otf")
STYLE = {"size": 0.075, "y": 0.6, "color": "#ffffff", "highlight": "#ffd21f", "shadow": True, "outline": 0.0,
         "uppercase": False, "max_words": 1}


def _edit_scene(main):
    ed = bpy.data.scenes.get("GB_EDIT")
    if ed is None:
        ed = bpy.data.scenes.new("GB_EDIT")
    r, m = ed.render, main.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = m.resolution_x, m.resolution_y, 100
    r.fps, r.fps_base = m.fps, m.fps_base
    ed.frame_start, ed.frame_end = main.frame_start, main.frame_end
    from .look import _movie_output
    _movie_output(ed, "//render/final.mp4")
    ed.view_settings.view_transform = "Standard"
    ed.sequencer_colorspace_settings.name = "sRGB"
    se = ed.sequence_editor_create()
    for s in list(se.strips_all):
        try:
            se.strips.remove(s)
        except Exception:
            pass
    return ed, se


def build(vo=None, music=None, sfx_dir=None, frames_dir="//render/frames", captions=True, style=None,
          music_db=-16.0, duck_db=-10.0, vo_offset=0.0, use_scene=False):
    """Create/refresh the GB_EDIT scene. use_scene=True renders the 3D scene directly (no frame files)."""
    st = story.LAST
    main = bpy.data.scenes.get("Scene") or [s for s in bpy.data.scenes if s.name != "GB_EDIT"][0]
    ed, se = _edit_scene(main)
    ch = 1
    if use_scene:
        sv = se.strips.new_scene("film", main, ch, 1)
        sv.frame_final_end = main.frame_end + 1
    else:
        d = bpy.path.abspath(frames_dir)
        files = sorted(f for f in os.listdir(d) if f.lower().endswith((".jpg", ".png"))) if os.path.isdir(d) else []
        if not files:
            raise RuntimeError("No rendered frames in %s. Run gb.render.frames() first (or build(use_scene=True))." % d)
        sv = se.strips.new_image("film", os.path.join(d, files[0]), ch, 1)
        for f in files[1:]:
            sv.elements.append(f)
        sv.frame_final_end = 1 + len(files)
    ch += 1
    # voice-over
    vo_strip = None
    if vo and os.path.exists(bpy.path.abspath(vo)):
        vo_strip = se.strips.new_sound("voice", bpy.path.abspath(vo), ch, int(round(F(vo_offset))))
        vo_strip.volume = 1.0
        ch += 1
    # music with ducking under the voice
    if music and os.path.exists(bpy.path.abspath(music)):
        mu = se.strips.new_sound("music", bpy.path.abspath(music), ch, 1)
        mu.frame_final_end = main.frame_end + 1
        base = 10 ** (music_db / 20)
        duck = 10 ** ((music_db + duck_db) / 20)
        segs = _speech_segments(st)
        mu.volume = base
        mu.keyframe_insert("volume", frame=1)
        for a, b in segs:
            for f, v in ((F(a) - 6, base), (F(a), duck), (F(b), duck), (F(b) + 8, base)):
                mu.volume = v
                mu.keyframe_insert("volume", frame=max(1, f))
        end = main.frame_end
        for f, v in ((end - F(1.5) + 1, base), (end, 0.0)):
            mu.volume = v
            mu.keyframe_insert("volume", frame=f)
        ch += 1
    # sound effects
    for cue in st.get("sfx", []) or []:
        path = cue.get("file")
        if sfx_dir and path and not os.path.isabs(path):
            path = os.path.join(bpy.path.abspath(sfx_dir), path)
        if path and os.path.exists(path):
            s = se.strips.new_sound("sfx_%s" % os.path.basename(path), path, ch + (len(se.strips) % 3), int(round(F(cue["t"]))))
            s.volume = 10 ** (cue.get("gain_db", -6) / 20)
    ch += 3
    # captions
    if captions:
        sty = dict(STYLE)
        sty.update(st.get("caption_style") or {})
        sty.update(style or {})
        font = None
        if os.path.exists(FONT):
            font = bpy.data.fonts.load(FONT, check_existing=True)
        for c in st.get("captions", []) or []:
            txt = c["text"].upper() if sty["uppercase"] else c["text"]
            f0, f1 = int(round(F(c["t0"]))), int(round(F(c["t1"])))
            if f1 <= f0:
                f1 = f0 + 2
            t = se.strips.new_effect("cap", "TEXT", ch, frame_start=f0, length=f1 - f0) if _new_effect_has_length() else se.strips.new_effect("cap", "TEXT", ch, frame_start=f0, frame_end=f1)
            t.text = txt
            t.font_size = int(sty["size"] * ed.render.resolution_x) if sty["size"] < 1 else sty["size"]
            t.color = hexrgb(sty["highlight"] if c.get("hl") else sty["color"])
            if font:
                t.font = font
            try:
                t.use_shadow = bool(sty["shadow"])
                t.shadow_color = (0, 0, 0, 0.55)
                t.shadow_offset = 0.04
                t.shadow_blur = 0.35
            except Exception:
                pass
            if sty.get("outline"):
                try:
                    t.use_outline = True
                    t.outline_color = (0, 0, 0, 1)
                    t.outline_width = sty["outline"]
                except Exception:
                    pass
            t.location = (0.5, sty["y"])
            try:
                t.anchor_x, t.anchor_y = "CENTER", "CENTER"
            except Exception:
                t.align_x, t.align_y = "CENTER", "CENTER"
            t.wrap_width = 0.9
        ch += 1
    # white flashes
    for fl in st.get("flashes", []) or []:
        f0 = int(round(F(fl["t"])))
        n = max(2, int(round(F(fl.get("dur", 0.25)) - 1)))
        c = se.strips.new_effect("flash", "COLOR", ch, frame_start=f0, length=n) if _new_effect_has_length() else se.strips.new_effect("flash", "COLOR", ch, frame_start=f0, frame_end=f0 + n)
        c.color = hexrgb(fl.get("color", "#ffffff"))[:3]
        c.blend_type = "ADD"
        c.blend_alpha = 1.0
        c.keyframe_insert("blend_alpha", frame=f0)
        c.blend_alpha = 0.0
        c.keyframe_insert("blend_alpha", frame=f0 + n)
    # fade out at the end
    try:
        fo = se.strips.new_effect("fadeout", "COLOR", ch + 1, frame_start=main.frame_end - 18, length=19) if _new_effect_has_length() else se.strips.new_effect("fadeout", "COLOR", ch + 1, frame_start=main.frame_end - 18, frame_end=main.frame_end + 1)
        fo.color = (0, 0, 0)
        fo.blend_alpha = 0.0
        fo.keyframe_insert("blend_alpha", frame=main.frame_end - 18)
        fo.blend_alpha = 1.0
        fo.keyframe_insert("blend_alpha", frame=main.frame_end)
    except Exception:
        pass
    print("[GB] EDIT ready: %d strips, %d captions" % (len(se.strips_all), len(st.get("captions", []) or [])))
    return ed


def _new_effect_has_length():
    import inspect
    try:
        fn = bpy.types.StripsTopLevel.new_effect if hasattr(bpy.types, "StripsTopLevel") else None
        if fn is None:
            return True
        return "length" in [p.identifier for p in fn.bl_rna.functions["new_effect"].parameters]
    except Exception:
        return True


def _speech_segments(st, gap=0.6):
    words = []
    for c in st.get("captions", []) or []:
        words.append((c["t0"], c["t1"]))
    words.sort()
    segs = []
    for a, b in words:
        if segs and a - segs[-1][1] < gap:
            segs[-1][1] = max(segs[-1][1], b)
        else:
            segs.append([a, b])
    return segs

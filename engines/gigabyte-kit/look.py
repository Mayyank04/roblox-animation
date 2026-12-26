"""Lighting, sky, render settings and colour grade.

    gb.look.setup(w=1080, h=1920, fps=30, engine="EEVEE")   # once per project
    gb.look.apply("golden")                                  # any preset below, any time

Presets: golden, morning, noon, dusk, night, overcast, storm, inferno, frost, interior.
Each preset sets: sky, sun (angle/colour/strength), haze, exposure, and the colour grade.
"""
import bpy, math
from mathutils import Euler
from .util import hexrgb, col, link

PRESETS = {
    #           sun elev, azim, sun colour,  sun W, sun angle, sky strength, sky tint,   haze colour, haze, exposure, grade (temp, sat, contrast, tint hex, tint amount)
    "golden":   dict(elev=11, azim=-35, sun="#ffd19a", sunw=3.2, ang=2.5, sky=0.9, tint="#ffc58a", haze="#f3c896", fog=0.35, expo=0.45, sat=1.12, con=0.12, gtint="#ffb36b", gamt=0.08),
    "morning":  dict(elev=22, azim=60, sun="#fff1dc", sunw=2.8, ang=2.0, sky=1.0, tint=None, haze="#d9e6f2", fog=0.30, expo=0.2, sat=1.06, con=0.08, gtint="#bcd6ff", gamt=0.04),
    "noon":     dict(elev=55, azim=20, sun="#fffaf0", sunw=3.0, ang=1.5, sky=1.0, tint=None, haze="#dbe8f5", fog=0.22, expo=0.05, sat=1.08, con=0.10, gtint=None, gamt=0.0),
    "dusk":     dict(elev=2.5, azim=-60, sun="#ff9a5a", sunw=2.2, ang=4.0, sky=0.7, tint="#ff9b6b", haze="#ff9f7a", fog=0.45, expo=0.55, sat=1.15, con=0.14, gtint="#ff7a5c", gamt=0.10),
    "night":    dict(elev=-6, azim=40, sun="#9fb8ff", sunw=0.4, ang=1.0, sky=0.08, tint="#1b2a55", haze="#1d2b4d", fog=0.30, expo=0.6, sat=1.05, con=0.16, gtint="#3a5cff", gamt=0.10),
    "overcast": dict(elev=35, azim=10, sun="#e8eef5", sunw=0.9, ang=25, sky=0.8, tint="#b8c2cc", haze="#c9d1d9", fog=0.45, expo=0.15, sat=0.92, con=0.06, gtint=None, gamt=0.0),
    "storm":    dict(elev=25, azim=10, sun="#c9d3e0", sunw=0.6, ang=30, sky=0.45, tint="#5b6675", haze="#6b7686", fog=0.6, expo=0.35, sat=0.75, con=0.18, gtint="#5b7bb0", gamt=0.12),
    "inferno":  dict(elev=14, azim=-20, sun="#ff8a4a", sunw=3.0, ang=5.0, sky=0.8, tint="#e0704a", haze="#c0583a", fog=0.45, expo=0.5, sat=1.15, con=0.16, gtint="#ff5a2a", gamt=0.12),
    "frost":    dict(elev=18, azim=80, sun="#e3f1ff", sunw=2.8, ang=3.0, sky=1.0, tint="#cfe6ff", haze="#cfe2f5", fog=0.40, expo=0.1, sat=0.95, con=0.10, gtint="#7fb6ff", gamt=0.10),
    "interior": dict(elev=30, azim=120, sun="#ffe2b8", sunw=2.0, ang=4.0, sky=0.5, tint=None, haze="#f0d8b8", fog=0.0, expo=0.4, sat=1.08, con=0.10, gtint="#ffb36b", gamt=0.06),
}

CURRENT = {"preset": None}


def setup(w=1080, h=1920, fps=30, engine="EEVEE", quality="final", motion_blur=True):
    """Render settings for vertical Shorts. engine: EEVEE (fast, default) or CYCLES (slow, best)."""
    s = bpy.context.scene
    r = s.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    r.fps, r.fps_base = int(fps), 1.0
    s.frame_start = 1
    if engine.upper().startswith("CYC"):
        r.engine = "CYCLES"
        c = s.cycles
        c.samples = 48 if quality == "draft" else 160
        c.use_denoising = True
        c.max_bounces = 6
        c.caustics_reflective = c.caustics_refractive = False
        try:
            prefs = bpy.context.preferences.addons["cycles"].preferences
            for t in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
                try:
                    prefs.compute_device_type = t
                    prefs.get_devices()
                    if any(d.type == t for d in prefs.devices):
                        for d in prefs.devices:
                            d.use = True
                        c.device = "GPU"
                        break
                except Exception:
                    continue
        except Exception:
            pass
    else:
        r.engine = "BLENDER_EEVEE"
        e = s.eevee
        e.taa_render_samples = 32 if quality == "draft" else 96
        for k, v in (("use_raytracing", True), ("use_shadows", True), ("use_volumetric_shadows", True),
                     ("shadow_ray_count", 2), ("shadow_step_count", 8), ("volumetric_tile_size", "4"),
                     ("volumetric_end", 600.0), ("fast_gi_ray_count", 4)):
            try:
                setattr(e, k, v)
            except Exception:
                pass
        try:
            e.ray_tracing_options.resolution_scale = "2"
        except Exception:
            pass
    r.use_motion_blur = bool(motion_blur)
    try:
        r.motion_blur_shutter = 0.45
    except Exception:
        pass
    r.film_transparent = False
    vs = s.view_settings
    vs.view_transform = "AgX"
    try:
        vs.look = "AgX - Punchy"
    except Exception:
        pass
    s.view_layers[0].use_pass_mist = True
    # final movie output (the EDIT scene renders the finished Short; see post.py)
    _movie_output(s)
    return s


def _movie_output(s, path="//render/final.mp4"):
    r = s.render
    im = r.image_settings
    try:
        im.media_type = "VIDEO"
    except Exception:
        pass
    im.file_format = "FFMPEG"
    r.ffmpeg.format = "MPEG4"
    r.ffmpeg.codec = "H264"
    try:
        r.ffmpeg.constant_rate_factor = "HIGH"
        r.ffmpeg.ffmpeg_preset = "GOOD"
    except Exception:
        pass
    r.ffmpeg.audio_codec = "AAC"
    r.ffmpeg.audio_bitrate = 192
    r.ffmpeg.audio_mixrate = 48000
    r.ffmpeg.audio_channels = "STEREO"
    r.filepath = path


def _world():
    s = bpy.context.scene
    w = bpy.data.worlds.get("GB_World")
    if w is None:
        w = bpy.data.worlds.new("GB_World")
    s.world = w
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    return w, nt


def _sun():
    ob = bpy.data.objects.get("GB_Sun")
    if ob is None:
        L = bpy.data.lights.new("GB_Sun", "SUN")
        ob = bpy.data.objects.new("GB_Sun", L)
        link(ob, "GB_Light")
    return ob


def apply(name="golden", **over):
    """Apply a look preset. Override any field: apply('golden', elev=6, fog=0.5)."""
    p = dict(PRESETS[name])
    p.update(over)
    CURRENT["preset"] = name
    s = bpy.context.scene
    # --- sky
    w, nt = _world()
    sky = nt.nodes.new("ShaderNodeTexSky")
    for t in ("MULTIPLE_SCATTERING", "NISHITA", "HOSEK_WILKIE"):
        try:
            sky.sky_type = t
            break
        except Exception:
            continue
    try:
        sky.sun_elevation = math.radians(max(p["elev"], -1.0))
        sky.sun_rotation = math.radians(p["azim"] + 180)
        sky.altitude = 200
        sky.air_density = 1.0
        sky.aerosol_density = 1.0 + p["fog"] * 2
        sky.sun_intensity = 0.4
        sky.sun_disc = p["elev"] > 0
    except Exception:
        pass
    sky.name = "GB_sky"
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.name = "GB_bg"
    bg.inputs["Strength"].default_value = p["sky"] * (0.13 if p["elev"] > 0 else 2.5)
    src = sky.outputs[0]
    if p.get("tint"):
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.blend_type = "MULTIPLY" if p["elev"] > 0 else "MIX"
        mix.inputs["Factor"].default_value = p.get("tint_amt", 0.6) if p["elev"] > 0 else 1.0
        nt.links.new(sky.outputs[0], mix.inputs[6])
        mix.inputs[7].default_value = hexrgb(p["tint"])
        if p["elev"] <= 0:
            # night: gradient from horizon tint to deep sky
            tc = nt.nodes.new("ShaderNodeTexCoord")
            sep = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(tc.outputs["Generated"], sep.inputs[0])
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value = 0.0
            mr.inputs["From Max"].default_value = 0.6
            nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
            mix.inputs[6].default_value = hexrgb("#2a3b6e")
            mix.inputs[7].default_value = hexrgb(p["tint"])
            nt.links.new(mr.outputs["Result"], mix.inputs["Factor"])
        src = mix.outputs[2]
    nt.links.new(src, bg.inputs["Color"])
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs[0], out.inputs["Surface"])
    # --- sun
    sun = _sun()
    sun.data.color = hexrgb(p["sun"])[:3]
    sun.data.energy = p["sunw"]
    sun.data.angle = math.radians(p["ang"])
    elev = max(p["elev"], 4) if p["elev"] > 0 else 35   # night: moonlight from above
    sun.rotation_euler = Euler((math.radians(90 - elev), 0, math.radians(p["azim"])), "XYZ")
    # --- mist (depth haze, mixed in the compositor)
    s.world.mist_settings.start = 15
    s.world.mist_settings.depth = 400 if p["fog"] < 0.4 else 220
    s.world.mist_settings.falloff = "QUADRATIC"
    s.view_settings.exposure = p["expo"]
    grade(p)
    return p


def grade(p=None, **over):
    """Compositor: haze from the mist pass, bloom, contrast/saturation, mood tint, vignette."""
    if p is None:
        p = dict(PRESETS[CURRENT["preset"] or "golden"])
    p.update(over)
    s = bpy.context.scene
    ng = bpy.data.node_groups.get("GB_Grade")
    if ng is None:
        ng = bpy.data.node_groups.new("GB_Grade", "CompositorNodeTree")
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    for n in list(ng.nodes):
        ng.nodes.remove(n)
    try:
        s.compositing_node_group = ng
    except Exception:
        s.use_nodes = True
    N, Lk = ng.nodes, ng.links
    rl = N.new("CompositorNodeRLayers")
    img = rl.outputs["Image"]
    # haze
    if p.get("fog", 0) > 0 and "Mist" in rl.outputs:
        fog = N.new("ShaderNodeMix")
        fog.data_type = "RGBA"
        fog.name = "GB_haze"
        mul = N.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        mul.inputs[1].default_value = p["fog"]
        Lk.new(rl.outputs["Mist"], mul.inputs[0])
        Lk.new(mul.outputs[0], fog.inputs["Factor"])
        Lk.new(img, fog.inputs[6])
        fog.inputs[7].default_value = hexrgb(p["haze"])
        img = fog.outputs[2]
    # bloom
    gl = N.new("CompositorNodeGlare")
    try:
        gl.inputs["Type"].default_value = "Bloom"
        gl.inputs["Quality"].default_value = "Medium"
        gl.inputs["Threshold"].default_value = 1.0
        gl.inputs["Strength"].default_value = 0.35
        gl.inputs["Size"].default_value = 0.6
    except Exception:
        pass
    Lk.new(img, gl.inputs["Image"])
    img = gl.outputs[0]
    # contrast / saturation
    bc = N.new("CompositorNodeBrightContrast")
    bc.inputs["Contrast"].default_value = p.get("con", 0.1) * 100 * 0.25
    Lk.new(img, bc.inputs["Image"])
    hs = N.new("CompositorNodeHueSat")
    hs.inputs["Saturation"].default_value = p.get("sat", 1.0)
    Lk.new(bc.outputs[0], hs.inputs["Image"])
    img = hs.outputs[0]
    # mood tint (soft light)
    if True:
        p.setdefault("gtint", "#ffffff")
        tm = N.new("ShaderNodeMix")
        tm.data_type = "RGBA"
        tm.name = "GB_tint"
        tm.blend_type = "MULTIPLY"
        tm.inputs["Factor"].default_value = (p.get("gamt") or 0.0) * 2.5
        Lk.new(img, tm.inputs[6])
        tm.inputs[7].default_value = hexrgb(p.get("gtint") or "#ffffff")
        img = tm.outputs[2]
    # vignette
    em = N.new("CompositorNodeEllipseMask")
    try:
        em.inputs["Size"].default_value = (0.95, 0.85)
    except Exception:
        pass
    bl = N.new("CompositorNodeBlur")
    try:
        bl.inputs["Size"].default_value = (300, 300)
    except Exception:
        try:
            bl.size_x = bl.size_y = 300
        except Exception:
            pass
    Lk.new(em.outputs[0], bl.inputs[0])
    vg = N.new("ShaderNodeMix")
    vg.data_type = "RGBA"
    vg.blend_type = "MULTIPLY"
    inv = N.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    Lk.new(bl.outputs[0], inv.inputs[1])
    sc = N.new("ShaderNodeMath")
    sc.operation = "MULTIPLY"
    sc.inputs[1].default_value = 0.45
    Lk.new(inv.outputs[0], sc.inputs[0])
    Lk.new(sc.outputs[0], vg.inputs["Factor"])
    Lk.new(img, vg.inputs[6])
    vg.inputs[7].default_value = (0.02, 0.02, 0.03, 1)
    img = vg.outputs[2]
    go = N.new("NodeGroupOutput")
    Lk.new(img, go.inputs[0])
    return ng


def practical(name, loc, color="#ffb066", power=60.0, radius=0.3, kind="POINT"):
    """A real light in the world: street lamp, window glow, torch, fire."""
    L = bpy.data.lights.new(name, kind)
    L.color = hexrgb(color)[:3]
    L.energy = power
    try:
        L.shadow_soft_size = radius
    except Exception:
        pass
    ob = bpy.data.objects.new(name, L)
    ob.location = loc
    link(ob, "GB_Light")
    return ob


def key_light(target, power=400, color="#fff2dc", dist=4.0, side=1, height=2.2):
    """Soft area key light for a character close-up (rim/fill)."""
    from mathutils import Vector
    t = Vector(target)
    L = bpy.data.lights.new("GB_Key", "AREA")
    L.energy = power
    L.color = hexrgb(color)[:3]
    L.size = 2.5
    ob = bpy.data.objects.new("GB_Key", L)
    ob.location = t + Vector((side * dist * 0.7, -dist * 0.7, height))
    d = t - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    link(ob, "GB_Light")
    return ob


def key(t, name, **over):
    """Switch the mood at time t (a cut) without rebuilding: keys sun, sky strength, exposure, tint, haze.
    Call apply() once first (story start); then key() for shots that need another look."""
    p = dict(PRESETS[name])
    p.update(over)
    s = bpy.context.scene
    from .util import F
    f = F(t)
    sun = _sun()
    sun.data.color = hexrgb(p["sun"])[:3]
    sun.data.energy = p["sunw"]
    elev = max(p["elev"], 4) if p["elev"] > 0 else 35
    sun.rotation_euler = Euler((math.radians(90 - elev), 0, math.radians(p["azim"])), "XYZ")
    for path, ob in (("color", sun.data), ("energy", sun.data), ("rotation_euler", sun)):
        ob.keyframe_insert(path, frame=f)
    w = s.world
    if w and w.node_tree:
        bg = w.node_tree.nodes.get("GB_bg")
        if bg:
            bg.inputs["Strength"].default_value = p["sky"] * (0.13 if p["elev"] > 0 else 2.5)
            bg.inputs["Strength"].keyframe_insert("default_value", frame=f)
        sky = w.node_tree.nodes.get("GB_sky")
        if sky:
            try:
                sky.sun_elevation = math.radians(max(p["elev"], -1.0))
                sky.keyframe_insert("sun_elevation", frame=f)
            except Exception:
                pass
    s.view_settings.exposure = p["expo"]
    s.view_settings.keyframe_insert("exposure", frame=f)
    ng = s.compositing_node_group
    if ng:
        tm = ng.nodes.get("GB_tint")
        if tm:
            tm.inputs["Factor"].default_value = (p.get("gamt") or 0) * 2.5
            tm.inputs[7].default_value = hexrgb(p.get("gtint") or "#ffffff")
            tm.inputs["Factor"].keyframe_insert("default_value", frame=f)
            tm.inputs[7].keyframe_insert("default_value", frame=f)
        hz = ng.nodes.get("GB_haze")
        if hz:
            hz.inputs[7].default_value = hexrgb(p["haze"])
            hz.inputs[7].keyframe_insert("default_value", frame=f)
    _constant_keys()


def _constant_keys():
    """Mood switches happen on cuts: make every look key CONSTANT."""
    s = bpy.context.scene
    from .util import fcurves_of
    ids = [s, _sun(), _sun().data]
    if s.world:
        ids.append(s.world.node_tree)
    if s.compositing_node_group:
        ids.append(s.compositing_node_group)
    for idb in ids:
        try:
            for fc in fcurves_of(idb):
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"
        except Exception:
            pass

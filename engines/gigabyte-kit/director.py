"""Cameras. One camera per shot, bound to a timeline marker (Blender switches cameras at each cut).

    gb.director.shot(t0, t1, on="mo", shot="medium", angle="eye", side="front", move="push")
    gb.director.shot(t0, t1, pos=[0,-60,30], look=[0,0,5], move="drone")      # explicit establishing

shot:  extreme close medium cowboy full wide establishing
angle: eye low high top worm
side:  front front-left front-right left right behind behind-left behind-right
move:  push pull static orbit-left orbit-right crane-up crane-down track-left track-right
       zoom-in zoom-out drone handheld rise fall
"""
import bpy, math
from mathutils import Vector
from .util import STATE, F, empty, link, resolve, fcurves_of, col, hexrgb

SIZE = {"extreme": 0.42, "close": 0.85, "medium": 1.45, "cowboy": 1.8, "full": 2.6, "wide": 7.0, "establishing": 40.0}
WIDTH = {"extreme": 0.55, "close": 1.0, "medium": 1.75, "cowboy": 2.2, "full": 2.6, "wide": 7.0, "establishing": 40.0}
AIM = {"extreme": 0.93, "close": 0.88, "medium": 0.78, "cowboy": 0.7, "full": 0.55, "wide": 0.45, "establishing": 0.3}
SIDE = {"front": 0, "front-left": 35, "front-right": -35, "left": 90, "right": -90, "behind": 180,
        "behind-left": 145, "behind-right": -145}
ANGLE = {"eye": 0.0, "low": -0.32, "high": 0.45, "top": 1.0, "worm": -0.6}
FSTOP = {"extreme": 1.8, "close": 2.2, "medium": 2.8, "cowboy": 3.5, "full": 4.5, "wide": 8.0, "establishing": 16.0}
SHOTS = []


def _subject(on, t):
    """(aim point, height, heading) of the subject(s) at time t."""
    sc = bpy.context.scene
    f = F(t) + 0.02
    sc.frame_set(int(f), subframe=f - int(f))
    names = on if isinstance(on, (list, tuple)) and on and isinstance(on[0], str) else [on]
    pts, hs, heads = [], [], []
    for n in names:
        a = STATE["actors"].get(n) if isinstance(n, str) else None
        if a is not None:
            base = a.root.matrix_world.translation.copy()
            pts.append(base)
            hs.append(getattr(a, "height", 2.0))
            heads.append(math.degrees(a.root.matrix_world.to_euler().z))
        else:
            p = resolve(n)
            pts.append(p)
            hs.append(2.0)
            sp = STATE["spots"].get(n) if isinstance(n, str) else None
            heads.append(sp[1] if sp else 0.0)
    c = sum(pts, Vector()) / len(pts)
    spread = max([(p - c).length for p in pts] + [0.0])
    return c, max(hs), heads[0], spread


def _cam(name, lens=35.0):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_fit = "VERTICAL"
    cd.sensor_height = 24.0 * (16 / 9) if bpy.context.scene.render.resolution_y > bpy.context.scene.render.resolution_x else 24.0
    cd.clip_start = 0.05
    cd.clip_end = 5000
    ob = bpy.data.objects.new(name, cd)
    link(ob, "GB_Cameras")
    return ob


def _vfov(cam):
    return cam.data.angle_y


def shot(t0, t1, on=None, shot="medium", angle="eye", side="front", move="push", amount=1.0, lens=None,
         pos=None, look=None, dof=True, offset=None, look_offset=None, yaw=None, roll=0.0, follow=True,
         handheld=0.6, fstop=None, through=False, name=None, dist=None, height=None, fill=1.0, fill_color="#fff1e0"):
    """Create the camera for one shot [t0, t1). Returns the camera object."""
    i = len(SHOTS) + 1
    name = name or "CAM_%02d" % i
    lens = lens or {"extreme": 85, "close": 65, "medium": 45, "cowboy": 40, "full": 35, "wide": 28, "establishing": 24}.get(shot, 40)
    cam = _cam(name, lens)
    aim = empty("GB_aim_%02d" % i, (0, 0, 0), "GB_Cameras", 0.2)
    aim.hide_render = True
    tr = cam.constraints.new("TRACK_TO")
    tr.target = aim
    tr.track_axis = "TRACK_NEGATIVE_Z"
    tr.up_axis = "UP_Y"
    dur = max(t1 - t0, 0.1)
    samples = [t0 + dur * k / 4 for k in range(5)] if (follow and on is not None) else [t0, t1]
    if pos is not None:
        p0 = Vector(pos)
        a0 = Vector(look) if look is not None else (resolve(on) if on is not None else Vector((0, 0, 0)))
        aims = [(t0, a0), (t1, a0)]
        base_dist = (a0 - p0).length
        heading = 0.0
        h = 2.0
    else:
        c, h, heading, spread = _subject(on, t0)
        _, _, heading_mid, _ = _subject(on, t0 + dur * 0.45)
        if abs(((heading_mid - heading) + 180) % 360 - 180) > 60:
            heading = heading_mid
        frame_h = SIZE.get(shot, 1.45) * (h / 1.9 if shot in ("extreme", "close", "medium", "cowboy", "full") else 1.0) + spread * 1.2
        aim_z = h * AIM.get(shot, 0.7) if shot not in ("wide", "establishing") else frame_h * 0.25
        vf = _vfov(cam)
        frame_w = WIDTH.get(shot, 1.75) * (h / 1.9 if shot in ("extreme", "close", "medium", "cowboy", "full") else 1.0) + spread * 2.0
        dh = (frame_h / 2) / math.tan(vf / 2)
        rs = bpy.context.scene.render
        hf = math.tan(vf / 2) * rs.resolution_x / rs.resolution_y
        dw = (frame_w / 2) / hf
        base_dist = dist or max(dh, dw)
        aims = []
        for ts in samples:
            cc, _, _, _ = _subject(on, ts)
            aims.append((ts, cc + Vector((0, 0, aim_z))))
        a0 = aims[0][1]
        hd = math.radians((yaw if yaw is not None else heading) + SIDE.get(side, 0))
        fwd = Vector((-math.sin(hd), math.cos(hd), 0))
        el = ANGLE.get(angle, 0.0)
        if angle == "top":
            p0 = a0 + Vector((0, 0, base_dist)) - fwd * 0.01
        else:
            p0 = a0 + fwd * base_dist * math.cos(el * 0.9) + Vector((0, 0, base_dist * math.sin(el * 0.9)))
            if angle == "worm":
                p0.z = max(a0.z - h * 0.6, 0.15)
        if height is not None:
            p0.z = height
        p0.z = max(p0.z, _ground_under(p0) + 0.25)
    if offset:
        p0 = p0 + Vector(offset)
    if look_offset:
        aims = [(ts, ap + Vector(look_offset)) for ts, ap in aims]
    # obstruction check: keep the camera in front of walls between it and the subject
    if not through and on is not None and pos is None:
        p0 = _unblock(a0, p0)
    # movement
    d = p0 - a0
    right = d.cross(Vector((0, 0, 1))).normalized() if d.length > 1e-3 and abs(d.normalized().z) < 0.99 else Vector((1, 0, 0))
    k = amount
    p1 = p0.copy()
    lens1 = lens
    if move == "push":
        p1 = a0 + d * (1 - 0.14 * k)
    elif move == "pull":
        p0, p1 = a0 + d * (1 - 0.12 * k), p0
    elif move in ("orbit-left", "orbit-right"):
        ang = math.radians(22 * k) * (1 if move == "orbit-left" else -1)
        rot = _rotz(ang)
        p1 = a0 + rot @ d
    elif move == "crane-up":
        p1 = p0 + Vector((0, 0, max(d.length * 0.25, 0.6) * k))
    elif move == "crane-down":
        p0, p1 = p0 + Vector((0, 0, max(d.length * 0.25, 0.6) * k)), p0
    elif move in ("track-left", "track-right"):
        p1 = p0 + right * (d.length * 0.25 * k) * (-1 if move == "track-left" else 1)
    elif move == "zoom-in":
        lens1 = lens * (1 + 0.35 * k)
    elif move == "zoom-out":
        lens, lens1 = lens * (1 + 0.35 * k), lens
    elif move == "drone":
        p1 = p0 + (a0 - p0).normalized() * d.length * 0.18 * k + Vector((0, 0, d.length * 0.05 * k))
    elif move == "rise":
        p1 = p0 + Vector((0, 0, d.length * 0.4 * k))
    elif move == "fall":
        p1 = p0 - Vector((0, 0, d.length * 0.3 * k))
    # keys: the camera travels with a moving subject (offset from the aim point), plus its own move
    moving = len(aims) > 2 and (aims[-1][1] - aims[0][1]).length > 0.6
    if moving:
        off0, off1 = p0 - a0, p1 - a0
        for ts, ap in aims:
            u = (ts - t0) / dur
            cam.location = ap + off0.lerp(off1, u)
            cam.location.z = max(cam.location.z, _ground_under(cam.location) + 0.25)
            cam.keyframe_insert("location", frame=F(ts))
    else:
        cam.location = p0
        cam.keyframe_insert("location", frame=F(t0))
        cam.location = p1
        cam.keyframe_insert("location", frame=F(t1))
    cam.data.lens = lens
    cam.data.keyframe_insert("lens", frame=F(t0))
    cam.data.lens = lens1
    cam.data.keyframe_insert("lens", frame=F(t1))
    for ts, ap in aims:
        aim.location = ap
        aim.keyframe_insert("location", frame=F(ts))
    for ob in (cam, cam.data, aim):
        for fc in fcurves_of(ob):
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
            fc.extrapolation = "CONSTANT"
    if move in ("push", "pull", "drone", "rise", "fall", "zoom-in", "zoom-out"):
        # slow, steady move: linear-ish with soft ends
        for fc in fcurves_of(cam) + fcurves_of(cam.data):
            for kp in fc.keyframe_points:
                kp.interpolation = "SINE"
                kp.easing = "EASE_IN_OUT" if move in ("drone",) else "EASE_OUT"
    if roll:
        cam.rotation_euler.z = math.radians(roll)
    # handheld drift
    if handheld and move != "static":
        for fc in fcurves_of(cam):
            if fc.data_path == "location":
                m = fc.modifiers.new("NOISE")
                m.scale = 60
                m.strength = 0.012 * handheld * max(d.length, 1.0) ** 0.5
                m.phase = i * 7.3 + fc.array_index
    # depth of field
    if dof and shot not in ("establishing",):
        cam.data.dof.use_dof = True
        cam.data.dof.focus_object = aim
        cam.data.dof.aperture_fstop = fstop or FSTOP.get(shot, 4.0)
    # soft fill light that travels with this camera and is only on during this shot
    if fill and pos is None and shot not in ("wide", "establishing"):
        L = bpy.data.lights.new("GB_fill_%02d" % i, "AREA")
        L.size = max(1.5, d.length * 0.6)
        L.color = hexrgb(fill_color)[:3]
        ob = bpy.data.objects.new("GB_fill_%02d" % i, L)
        link(ob, "GB_Cameras")
        ob.parent = cam
        ob.location = (d.length * 0.35, d.length * 0.25, 0)
        ob.rotation_euler = (0, math.radians(18), 0)
        power = 22.0 * fill * max(d.length, 1.5) ** 2
        for tt, e in ((0, 0.0), (t0, power), (t1, 0.0)):
            L.energy = e
            L.keyframe_insert("energy", frame=F(tt))
        for fc in fcurves_of(L):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
    # bind to the cut
    sc = bpy.context.scene
    mk = sc.timeline_markers.new("S%02d" % i, frame=int(round(F(t0))))
    mk.camera = cam
    if sc.camera is None or i == 1:
        sc.camera = cam
    rec = {"i": i, "cam": cam, "aim": aim, "t0": t0, "t1": t1, "on": on, "shot": shot}
    SHOTS.append(rec)
    return cam


def _ground_under(p):
    from .util import ground_z
    try:
        return ground_z(p.x, p.y)
    except Exception:
        return 0.0


def _rotz(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 3, "Z")


def _unblock(aim, campos):
    """If something solid sits between the subject and the camera, move the camera in front of it."""
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    d = campos - aim
    L = d.length
    if L < 0.5:
        return campos
    dirn = d / L
    start = aim + dirn * 0.6
    hit, loc, n, idx, ob, mx = sc.ray_cast(dg, start, dirn, distance=L - 0.6)
    if hit and ob is not None and not ob.get("gb_ground") and not ob.name.startswith(("GB_Crowd", "CAM_")):
        new = loc - dirn * 0.35
        print("[GB] WARN camera blocked by %s, moved closer" % ob.name)
        return new
    return campos


def punch(t, amount=0.15, dur=0.18, cam=None):
    """Quick punch-in (lens zoom) on a word."""
    cam = cam or _cam_at(t)
    if cam is None:
        return
    L = cam.data.lens
    cam.data.keyframe_insert("lens", frame=F(t))
    cam.data.lens = L * (1 + amount)
    cam.data.keyframe_insert("lens", frame=F(t + dur))


def shake(t, dur=0.6, amount=0.08, cam=None):
    """Camera shake (impact, explosion, rumble)."""
    cam = cam or _cam_at(t)
    if cam is None:
        return
    for fc in fcurves_of(cam):
        if fc.data_path == "location":
            m = fc.modifiers.new("NOISE")
            m.scale = 2.5
            m.strength = amount
            m.use_restricted_range = True
            m.frame_start = F(t)
            m.frame_end = F(t + dur)
            m.blend_in = 1
            m.blend_out = F(dur * 0.6) - 1


def _cam_at(t):
    best = None
    for s in SHOTS:
        if s["t0"] <= t < s["t1"] + 1e-3:
            best = s["cam"]
    return best


def reset():
    SHOTS.clear()
    sc = bpy.context.scene
    for m in list(sc.timeline_markers):
        sc.timeline_markers.remove(m)

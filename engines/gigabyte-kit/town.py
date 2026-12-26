"""Town builder (free skill): streets, houses, shops, trees, lamps, cars, rooms and furniture.
Everything registers named spots so the story can say place: {"mo": "h1_door"}.

    gb.town.ground(200)
    gb.town.street((0, -60), (0, 60), width=8)          # road along Y with sidewalks
    gb.town.house("h1", (12, 0), face=90, wall="#e8d9c0", roof="#9b3324")
    gb.town.quick(houses=6, night=False)                # a whole street in one call
"""
import bpy, math, random
from mathutils import Vector
from . import mats
from .util import (STATE, box, cylinder, sphere, plane, mesh_obj, link, col, spot, hexrgb, uv_project, rng, smooth)
from .look import practical

NIGHT = {"on": False}
WALLS = ["#e8d9c0", "#d9c7a7", "#c9d6e3", "#e3c9c9", "#d6e3c9", "#f0e6d2", "#c7b8a6", "#b9cfd9", "#e8e1cf"]
ROOFS = ["#9b3324", "#4a4f57", "#6b4a35", "#3d5a6b", "#7a2f2f", "#5a5f3a"]
TRIMS = ["#ffffff", "#f3efe6", "#2f3640", "#5a3b22"]
CARS = ["#c0392b", "#2c3e50", "#ecf0f1", "#2980b9", "#7f8c8d", "#16a085", "#d35400", "#1d1d1d"]


def _rot(v, deg):
    a = math.radians(deg)
    return Vector((v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a), v[2] if len(v) > 2 else 0))


def _place(objs, pos, face, coll=None):
    """Parent a list of parts to an empty at pos rotated by face (degrees)."""
    from .util import empty
    root = empty("GB_grp_%s" % objs[0].name, (pos[0], pos[1], pos[2] if len(pos) > 2 else 0), coll or "GB_World", 0.5)
    root.rotation_euler.z = math.radians(face)
    for o in objs:
        o.parent = root
    return root


def ground(size=240, mat=None, name="GB_Ground"):
    g = plane(name, (size, size), (0, 0, 0), mat or mats.grass(), "GB_World")
    uv_project(g, 0.25)
    g["gb_ground"] = 1
    return g


def street(a, b, width=8.0, sidewalk=2.6, lines=True, name="road"):
    """Straight road from a to b (x, y) with sidewalks and curbs."""
    a, b = Vector((a[0], a[1], 0)), Vector((b[0], b[1], 0))
    d = b - a
    L = d.length
    ang = math.degrees(math.atan2(d.y, d.x))
    mid = (a + b) / 2
    parts = []
    r = box("GB_%s_asphalt" % name, (L, width, 0.06), (0, 0, 0.0), mats.asphalt(), "GB_World", origin="bottom")
    r["gb_ground"] = 1
    parts.append(r)
    for s in (-1, 1):
        sw = box("GB_%s_walk%d" % (name, s), (L, sidewalk, 0.18), (0, s * (width / 2 + sidewalk / 2), 0), mats.sidewalk(), "GB_World", origin="bottom")
        sw["gb_ground"] = 1
        cb = box("GB_%s_curb%d" % (name, s), (L, 0.18, 0.2), (0, s * (width / 2 + 0.09), 0), mats.concrete(), "GB_World", origin="bottom")
        parts += [sw, cb]
    if lines:
        paint = mats.plain("#f2e9c9", 0.6, name="GB_paint")
        n = int(L / 6)
        for i in range(n):
            x = -L / 2 + 3 + i * 6
            parts.append(box("GB_%s_line%d" % (name, i), (2.6, 0.16, 0.012), (x, 0, 0.06), paint, "GB_World", origin="bottom"))
    root = _place(parts, mid, ang)
    for p in parts:
        uv_project(p, 0.5)
    spot("%s_center" % name, (mid.x, mid.y, 0.06), ang + 90)
    for s, nm in ((-1, "left"), (1, "right")):
        off = _rot((0, s * (width / 2 + sidewalk / 2), 0), ang)
        spot("%s_walk_%s" % (name, nm), (mid.x + off.x, mid.y + off.y, 0.18), ang + 90)
    return root


def window(name, w=1.2, h=1.4, frame="#ffffff", night=None):
    """A framed window as ONE group (empty) facing -Y. Move/rotate the returned group."""
    from .util import empty
    night = NIGHT["on"] if night is None else night
    g = mats.glass("#7fa3b8", night_glow=3.5 if night else 0.0)
    fr = mats.plastic(frame)
    grp = empty(name, (0, 0, 0), "GB_World", 0.3)
    parts = [box(name + "_glass", (w, 0.08, h), (0, 0, 0), g, "GB_World"),
             box(name + "_sill", (w + 0.25, 0.22, 0.08), (0, -0.08, -h / 2 - 0.04), fr, "GB_World"),
             box(name + "_top", (w + 0.2, 0.14, 0.1), (0, -0.04, h / 2 + 0.05), fr, "GB_World"),
             box(name + "_mid", (0.07, 0.12, h), (0, -0.03, 0), fr, "GB_World"),
             box(name + "_midh", (w, 0.12, 0.07), (0, -0.03, 0.1), fr, "GB_World")]
    for p in parts:
        p.parent = grp
    return [grp]


def house(name, pos, face=0.0, w=8.0, d=7.0, floors=1, wall=None, roof=None, trim=None, door="#7a2e2e", porch=True,
          chimney=None, garage=False, seed=None, night=None, fence=False):
    """A house facing `face` degrees (front door side). Spots: <name>_door, <name>_yard, <name>_porch, <name>_window."""
    R = rng(seed if seed is not None else hash(name) % 1000)
    wall = wall or R.choice(WALLS)
    roof = roof or R.choice(ROOFS)
    trim = trim or R.choice(TRIMS[:2])
    fh = 3.2
    H = fh * floors
    parts = []
    mw = mats.textured("wall_" + wall, wall, wall, scale=8, rough=0.85, bump=0.08)
    body = box("GB_%s_body" % name, (w, d, H), (0, 0, 0), mw, "GB_World", origin="bottom")
    uv_project(body, 0.5)
    parts.append(body)
    base = box("GB_%s_base" % name, (w + 0.3, d + 0.3, 0.45), (0, 0, 0), mats.concrete(), "GB_World", origin="bottom")
    parts.append(base)
    # trim bands at corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(box("GB_%s_corner%d%d" % (name, sx, sy), (0.22, 0.22, H), (sx * (w / 2), sy * (d / 2), 0), mats.plastic(trim), "GB_World", origin="bottom"))
    # gable roof (ridge along X)
    rh = d * 0.42
    ov = 0.5
    v = [(-w / 2 - ov, -d / 2 - ov, H), (w / 2 + ov, -d / 2 - ov, H), (w / 2 + ov, 0, H + rh), (-w / 2 - ov, 0, H + rh),
         (-w / 2 - ov, d / 2 + ov, H), (w / 2 + ov, d / 2 + ov, H)]
    f = [(0, 1, 2, 3), (3, 2, 5, 4)]
    rf = mesh_obj("GB_%s_roof" % name, v, f, "GB_World", mats.roof_tiles(roof))
    sol = rf.modifiers.new("thick", "SOLIDIFY")
    sol.thickness = 0.22
    uv_project(rf, 0.8)
    parts.append(rf)
    gv = [(-w / 2, -d / 2, H), (-w / 2, d / 2, H), (-w / 2, 0, H + rh * 0.98)]
    parts.append(mesh_obj("GB_%s_gableL" % name, gv, [(0, 1, 2)], "GB_World", mw))
    gv2 = [(w / 2, -d / 2, H), (w / 2, d / 2, H), (w / 2, 0, H + rh * 0.98)]
    parts.append(mesh_obj("GB_%s_gableR" % name, gv2, [(0, 2, 1)], "GB_World", mw))
    if chimney or (chimney is None and R.random() < 0.5):
        parts.append(box("GB_%s_chim" % name, (0.9, 0.9, rh + 1.2), (w * 0.28, d * 0.18, H), mats.brick("#7a3b2e"), "GB_World", origin="bottom"))
    # front is -Y in local space; door + windows
    parts.append(box("GB_%s_door" % name, (1.1, 0.12, 2.15), (-w * 0.18, -d / 2 - 0.02, 0.45), mats.wood(door), "GB_World", origin="bottom"))
    parts.append(box("GB_%s_doorframe" % name, (1.35, 0.1, 2.35), (-w * 0.18, -d / 2 + 0.01, 0.45), mats.plastic(trim), "GB_World", origin="bottom"))
    parts.append(sphere("GB_%s_knob" % name, 0.05, (-w * 0.18 + 0.38, -d / 2 - 0.1, 1.45), mats.plain("#d4af37", 0.3, 1.0), "GB_World"))
    win_x = [w * 0.2] if w < 7 else [w * 0.16, w * 0.36]
    k = 0
    for fl in range(floors):
        zc = 0.45 + fl * fh + 1.6
        xs = win_x if fl == 0 else [-w * 0.3, -w * 0.05, w * 0.2, w * 0.36][:max(2, int(w // 2.6))]
        for x in xs:
            for p in window("GB_%s_win%d" % (name, k), 1.2, 1.4, trim, night):
                p.location = (x, -d / 2 - 0.02, zc)
                parts.append(p)
            k += 1
        for side in (-1, 1):
            for p in window("GB_%s_sidewin%d_%d" % (name, fl, side), 1.1, 1.3, trim, night):
                p.rotation_euler.z = math.radians(90 * side)
                p.location = (side * (w / 2 + 0.02), 0, zc)
                parts.append(p)
    if porch:
        pd = 1.8
        parts.append(box("GB_%s_porch" % name, (w * 0.5, pd, 0.35), (-w * 0.18, -d / 2 - pd / 2, 0), mats.wood("#8a6a48"), "GB_World", origin="bottom"))
        parts.append(box("GB_%s_step" % name, (1.4, 0.6, 0.18), (-w * 0.18, -d / 2 - pd - 0.3, 0), mats.concrete(), "GB_World", origin="bottom"))
        for px in (-w * 0.18 - w * 0.22, -w * 0.18 + w * 0.22):
            parts.append(box("GB_%s_post%.0f" % (name, px * 10), (0.18, 0.18, 2.6), (px, -d / 2 - pd + 0.15, 0.35), mats.plastic(trim), "GB_World", origin="bottom"))
        parts.append(box("GB_%s_awning" % name, (w * 0.55, pd + 0.2, 0.15), (-w * 0.18, -d / 2 - pd / 2, 2.95), mats.roof_tiles(roof), "GB_World", origin="bottom"))
        if NIGHT["on"] if night is None else night:
            L = practical("GB_%s_porchlight" % name, (0, 0, 0), "#ffb066", 40, 0.2)
            parts.append(L)
            L.location = (-w * 0.18 + 0.9, -d / 2 - 0.3, 2.7)
    if garage:
        parts.append(box("GB_%s_garage" % name, (2.8, 0.1, 2.4), (w * 0.25, -d / 2 - 0.03, 0.45), mats.plastic("#e6e6e6"), "GB_World", origin="bottom"))
    root = _place(parts, pos, face)
    for o in parts:
        o["gb_house"] = name
    # spots (world)
    def W(local):
        p = _rot(local, face)
        return (pos[0] + p.x, pos[1] + p.y, (pos[2] if len(pos) > 2 else 0) + (local[2] if len(local) > 2 else 0))
    pd = 1.8 if porch else 0
    spot(name + "_door", W((-w * 0.18, -d / 2 - pd - 1.2, 0.0)), face + 180)
    spot(name + "_porch", W((-w * 0.18 + 0.8, -d / 2 - pd * 0.5, 0.35)), face + 180)
    spot(name + "_yard", W((w * 0.15, -d / 2 - pd - 4.0, 0.0)), face + 180)
    spot(name + "_window", W((w * 0.2, -d / 2 - 1.2, 0.0)), face)
    spot(name + "_side", W((w / 2 + 1.8, 0, 0)), face + 90)
    if fence:
        fence_line(W((-w / 2 - 1, -d / 2 - pd - 6, 0)), W((w / 2 + 1, -d / 2 - pd - 6, 0)), gap_center=True)
    return root


def fence_line(a, b, color="#f4f1ea", h=1.0, gap_center=False, name=None):
    a, b = Vector((a[0], a[1], 0)), Vector((b[0], b[1], 0))
    d = b - a
    L = d.length
    n = max(int(L / 0.35), 2)
    m = mats.plastic(color)
    parts = []
    for i in range(n + 1):
        t = i / n
        if gap_center and 0.43 < t < 0.57:
            continue
        p = a + d * t
        parts.append(box("GB_fencepost", (0.12, 0.08, h), (p.x, p.y, 0), m, "GB_World", origin="bottom"))
        pk = cylinder("GB_fencetip", 0.085, 0.15, 4, (p.x, p.y, h), m, "GB_World", r2=0.0)
        pk.rotation_euler.z = math.atan2(d.y, d.x) + math.pi / 4
        parts.append(pk)
    ang = math.atan2(d.y, d.x)
    for z in (0.3, 0.75):
        rail = box("GB_fencerail", (L, 0.06, 0.1), ((a.x + b.x) / 2, (a.y + b.y) / 2, z), m, "GB_World")
        rail.rotation_euler.z = ang
        parts.append(rail)
    return parts


def tree(pos, kind="round", h=None, seed=None, color=None):
    R = rng(seed if seed is not None else int(pos[0] * 13 + pos[1] * 7))
    x, y = pos[0], pos[1]
    z = pos[2] if len(pos) > 2 else 0
    parts = []
    if kind == "pine":
        h = h or R.uniform(6, 10)
        parts.append(cylinder("GB_trunk", 0.22, h * 0.3, 10, (x, y, z), mats.wood("#5a3b22"), "GB_World"))
        g = mats.textured("pine", "#1f3d2a", "#2f5a3a", scale=4, rough=0.9, bump=0.3)
        for i in range(4):
            r = h * (0.32 - i * 0.06)
            parts.append(cylinder("GB_pine", r, h * 0.3, 14, (x, y, z + h * (0.2 + i * 0.18)), g, "GB_World", r2=0.05))
    elif kind == "palm":
        h = h or R.uniform(7, 10)
        parts.append(cylinder("GB_palm", 0.25, h, 10, (x, y, z), mats.wood("#8a6a48"), "GB_World", r2=0.18))
        for i in range(7):
            lf = box("GB_frond", (3.2, 0.7, 0.06), (x, y, z + h), mats.plastic("#3f7d2c"), "GB_World")
            lf.rotation_euler = (math.radians(R.uniform(20, 35)), 0, math.radians(i * 51))
            lf.location = (x + math.cos(math.radians(i * 51)) * 1.3, y + math.sin(math.radians(i * 51)) * 1.3, z + h - 0.3)
            parts.append(lf)
    else:
        h = h or R.uniform(5, 8)
        parts.append(cylinder("GB_trunk", 0.28, h * 0.55, 10, (x, y, z), mats.wood("#5a3b22"), "GB_World", r2=0.2))
        leaf = mats.textured("leaf_" + (color or "a"), color or "#2f5a24", "#5a8a3a", scale=3, rough=0.85, bump=0.5)
        for i in range(R.randint(3, 5)):
            r = R.uniform(1.3, 2.1) * h / 6.5
            parts.append(_blob("GB_leaves", r, (x + R.uniform(-1, 1) * r * 0.6, y + R.uniform(-1, 1) * r * 0.6, z + h * 0.62 + R.uniform(-0.3, 0.6) * r), leaf, R))
    return parts


def _blob(name, r, loc, mat, R):
    s = sphere(name, r, loc, mat, "GB_World", seg=16, rings=8)
    dm = s.modifiers.new("lump", "DISPLACE")
    tx = bpy.data.textures.get("GB_lump") or bpy.data.textures.new("GB_lump", "CLOUDS")
    tx.noise_scale = 0.6
    dm.texture = tx
    dm.strength = r * 0.35
    s.rotation_euler = (R.uniform(0, 3), R.uniform(0, 3), R.uniform(0, 3))
    return s


def bush(pos, r=0.8, color="#3f6b2a"):
    R = rng(int(pos[0] * 31 + pos[1] * 17))
    return _blob("GB_bush", r, (pos[0], pos[1], r * 0.55), mats.textured("bush", color, "#6a9a3a", scale=4, bump=0.5), R)


def street_light(pos, face=0.0, night=None, h=5.0):
    night = NIGHT["on"] if night is None else night
    m = mats.plain("#2b2e33", 0.5, 0.6)
    x, y = pos[0], pos[1]
    parts = [cylinder("GB_lamppost", 0.09, h, 10, (x, y, 0), m, "GB_World")]
    arm = box("GB_lamparm", (1.2, 0.1, 0.1), (x, y, h), m, "GB_World")
    arm.rotation_euler.z = math.radians(face)
    off = _rot((0.6, 0, 0), face)
    arm.location = (x + off.x, y + off.y, h)
    parts.append(arm)
    lo = _rot((1.15, 0, 0), face)
    bulb = box("GB_lampbulb", (0.45, 0.3, 0.12), (x + lo.x, y + lo.y, h - 0.1), mats.emissive("#ffd9a0", 12 if night else 0.5), "GB_World")
    parts.append(bulb)
    if night:
        parts.append(practical("GB_lamp", (x + lo.x, y + lo.y, h - 0.4), "#ffb46b", 250, 0.3))
    return parts


def car(name, pos, face=0.0, color=None, kind="sedan"):
    """Blocky car. kind: sedan, van, truck, icecream, bus, police. Registers a Mover-ready root."""
    R = rng(hash(name) % 997)
    color = color or ({"icecream": "#f4f1ea", "bus": "#f2b705", "police": "#1d2b4d"}.get(kind) or R.choice(CARS))
    body_m = mats.plain(color, 0.25, 0.2, coat=0.6)
    glass = mats.plain("#1c2530", 0.05, 0.0)
    tire = mats.plain("#151515", 0.8)
    rim = mats.plain("#c8ccd2", 0.3, 0.9)
    L, W, H = {"sedan": (4.4, 1.9, 1.0), "van": (5.0, 2.1, 2.0), "truck": (5.6, 2.2, 1.4), "icecream": (6.0, 2.4, 2.6),
               "bus": (11.0, 2.6, 2.8), "police": (4.5, 1.9, 1.0)}.get(kind, (4.4, 1.9, 1.0))
    parts = [box("GB_%s_body" % name, (L, W, H), (0, 0, 0.45), body_m, "GB_World", bevel=0.12, origin="bottom")]
    if kind in ("sedan", "police"):
        parts.append(box("GB_%s_cabin" % name, (L * 0.55, W * 0.92, 0.75), (-L * 0.05, 0, 0.45 + H), body_m, "GB_World", bevel=0.15, origin="bottom"))
        parts.append(box("GB_%s_glass" % name, (L * 0.5, W * 0.94, 0.6), (-L * 0.05, 0, 0.5 + H), glass, "GB_World", bevel=0.12, origin="bottom"))
    elif kind == "truck":
        parts.append(box("GB_%s_cab" % name, (L * 0.35, W, 1.0), (L * 0.28, 0, 0.45 + H), body_m, "GB_World", bevel=0.12, origin="bottom"))
        parts.append(box("GB_%s_glass" % name, (L * 0.3, W * 1.01, 0.7), (L * 0.3, 0, 0.55 + H), glass, "GB_World", bevel=0.1, origin="bottom"))
    else:
        parts.append(box("GB_%s_glass" % name, (0.1, W * 0.85, H * 0.4), (L / 2 - 0.02, 0, 0.45 + H * 0.5), glass, "GB_World", origin="bottom"))
        for i in range(int(L // 1.6)):
            parts.append(box("GB_%s_sw%d" % (name, i), (1.1, W + 0.02, H * 0.3), (-L / 2 + 1.0 + i * 1.55, 0, 0.45 + H * 0.55), glass, "GB_World", origin="bottom"))
    if kind == "icecream":
        stripe = mats.plastic("#ff6fb1")
        parts.append(box("GB_%s_stripe" % name, (L * 1.002, W * 1.002, 0.25), (0, 0, 0.45 + H * 0.25), stripe, "GB_World", origin="bottom"))
        parts.append(sphere("GB_%s_cone" % name, 0.5, (-L * 0.15, 0, 0.45 + H + 0.75), mats.plastic("#f7a8c8"), "GB_World"))
        parts.append(cylinder("GB_%s_coneb" % name, 0.4, 0.8, 12, (-L * 0.15, 0, 0.45 + H), mats.plastic("#d9a066"), "GB_World", r2=0.05))
        parts.append(box("GB_%s_hatch" % name, (2.2, 0.08, 1.0), (-L * 0.1, -W / 2 - 0.03, 0.45 + H * 0.5), mats.emissive("#fff3d6", 2.0), "GB_World", origin="bottom"))
    if kind == "police":
        parts.append(box("GB_%s_lights" % name, (0.3, 1.2, 0.15), (-L * 0.05, 0, 1.2 + H), mats.emissive("#3a6bff", 15), "GB_World", origin="bottom"))
    for sx in (-1, 1):
        for sy in (-1, 1):
            w = cylinder("GB_%s_tire" % name, 0.42, 0.32, 18, (sx * L * 0.32, sy * (W / 2 - 0.05), 0.42), tire, "GB_World", origin="center")
            w.rotation_euler.x = math.radians(90)
            parts.append(w)
            r = cylinder("GB_%s_rim" % name, 0.22, 0.34, 12, (sx * L * 0.32, sy * (W / 2 - 0.04), 0.42), rim, "GB_World", origin="center")
            r.rotation_euler.x = math.radians(90)
            parts.append(r)
    hl = mats.emissive("#fff6dd", 8 if NIGHT["on"] else 1)
    for sy in (-1, 1):
        parts.append(box("GB_%s_hl" % name, (0.06, 0.35, 0.2), (L / 2 + 0.01, sy * W * 0.32, 0.45 + H * 0.55), hl, "GB_World"))
        parts.append(box("GB_%s_tl" % name, (0.06, 0.3, 0.18), (-L / 2 - 0.01, sy * W * 0.34, 0.45 + H * 0.55), mats.emissive("#ff2a2a", 3), "GB_World"))
    root = _place(parts, pos, face)
    root.name = "GB_" + name
    from .cast import Mover
    Mover(name, root)
    return root


def shop(name, pos, face=0.0, sign="SHOP", wall="#c9b28a", awning="#c0392b", w=9.0, d=7.0, night=None):
    """A shop with a big shop window, an awning and a text sign. Spots: <name>_door, <name>_front."""
    night = NIGHT["on"] if night is None else night
    H = 4.2
    parts = [box("GB_%s_body" % name, (w, d, H), (0, 0, 0), mats.brick(wall, "#e8e0d0", 3.0) if wall.startswith("#a") or wall.startswith("#8") else mats.textured("shop_" + wall, wall, wall, 8, 0.85, 0.08), "GB_World", origin="bottom")]
    parts.append(box("GB_%s_cornice" % name, (w + 0.4, d + 0.4, 0.4), (0, 0, H), mats.plastic("#ece6da"), "GB_World", origin="bottom"))
    parts.append(box("GB_%s_window" % name, (w * 0.55, 0.1, 2.0), (w * 0.12, -d / 2 - 0.02, 0.6), mats.glass("#9fc6d8", 3.0 if night else 0.4), "GB_World", origin="bottom"))
    parts.append(box("GB_%s_door" % name, (1.3, 0.1, 2.3), (-w * 0.3, -d / 2 - 0.02, 0.0), mats.glass("#5f7d8c", 1.5 if night else 0.0), "GB_World", origin="bottom"))
    aw = box("GB_%s_awning" % name, (w * 0.95, 1.6, 0.12), (0, -d / 2 - 0.75, 3.0), mats.flag(awning, "#ffffff"), "GB_World")
    aw.rotation_euler.x = math.radians(-14)
    parts.append(aw)
    sg = text("GB_%s_sign" % name, sign, (0, -d / 2 - 0.12, 3.55), size=0.75, color="#fff5d6", emit=4.0 if night else 0.6, align="CENTER")
    sg.rotation_euler.x = math.radians(90)
    parts.append(sg)
    parts.append(box("GB_%s_signboard" % name, (w * 0.8, 0.12, 0.95), (0, -d / 2 - 0.05, 3.2), mats.plain("#1d2733", 0.6), "GB_World", origin="bottom"))
    root = _place(parts, pos, face)

    def Wp(local):
        p = _rot(local, face)
        return (pos[0] + p.x, pos[1] + p.y, 0)
    spot(name + "_door", Wp((-w * 0.3, -d / 2 - 1.3, 0)), face + 180)
    spot(name + "_front", Wp((w * 0.12, -d / 2 - 2.5, 0)), face + 180)
    return root


def text(name, s, loc, size=1.0, color="#ffffff", emit=0.0, extrude=0.04, align="CENTER", font=None):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    if font:
        try:
            cu.font = bpy.data.fonts.load(font, check_existing=True)
        except Exception:
            pass
    ob = bpy.data.objects.new(name, cu)
    ob.location = loc
    link(ob, "GB_World")
    m = mats.emissive(color, emit) if emit > 0.5 else mats.plain(color, 0.5)
    cu.materials.append(m)
    return ob


def bench(pos, face=0.0):
    m = mats.wood("#8a5a33")
    p = [box("GB_benchseat", (1.8, 0.5, 0.08), (0, 0, 0.45), m, "GB_World"),
         box("GB_benchback", (1.8, 0.06, 0.45), (0, 0.24, 0.75), m, "GB_World")]
    for sx in (-0.75, 0.75):
        p.append(box("GB_benchleg", (0.08, 0.45, 0.45), (sx, 0, 0), mats.plain("#2b2e33", 0.5, 0.6), "GB_World", origin="bottom"))
    return _place(p, pos, face)


# ------------------------------------------------------------------ interiors
def room(name, pos=(0, 0, 0), w=6.0, d=5.0, h=3.0, wall="#e8dcc8", floor="wood", window_side=True, night=None, lamp=True):
    """Interior room open towards -Y (the camera side). Spots: <name>_center, <name>_bed, <name>_table, <name>_window."""
    night = NIGHT["on"] if night is None else night
    x, y, z = pos
    fm = mats.wood("#9a6b42") if floor == "wood" else mats.textured("floor_" + floor, floor, floor, 6, 0.6, 0.05)
    wm = mats.textured("roomwall_" + wall, wall, wall, scale=6, rough=0.9, bump=0.05)
    parts = [box("GB_%s_floor" % name, (w, d, 0.1), (0, 0, -0.1), fm, "GB_World", origin="bottom")]
    parts[0]["gb_ground"] = 1
    parts.append(box("GB_%s_back" % name, (w, 0.15, h), (0, d / 2, 0), wm, "GB_World", origin="bottom"))
    parts.append(box("GB_%s_left" % name, (0.15, d, h), (-w / 2, 0, 0), wm, "GB_World", origin="bottom"))
    parts.append(box("GB_%s_right" % name, (0.15, d, h), (w / 2, 0, 0), wm, "GB_World", origin="bottom"))
    parts.append(box("GB_%s_ceil" % name, (w, d, 0.1), (0, 0, h), mats.plastic("#f4f1ea"), "GB_World", origin="bottom"))
    parts.append(box("GB_%s_skirt" % name, (w, 0.05, 0.15), (0, d / 2 - 0.1, 0), mats.plastic("#ffffff"), "GB_World", origin="bottom"))
    if window_side:
        for p in window("GB_%s_win" % name, 1.6, 1.4, "#ffffff", night=False):
            p.location = (w * 0.2, d / 2 - 0.1, 1.7)
            p.rotation_euler.z = math.radians(180)
            parts.append(p)
        if not night:
            L = bpy.data.lights.new("GB_%s_sunwin" % name, "AREA")
            L.energy = 450
            L.size = 1.6
            L.color = hexrgb("#fff1d6")[:3]
            lo = bpy.data.objects.new("GB_%s_sunwin" % name, L)
            lo.location = (w * 0.2, d / 2 + 0.6, 1.7)
            lo.rotation_euler = (math.radians(-75), 0, 0)
            link(lo, "GB_Light")
            parts.append(lo)
    if lamp:
        parts.append(practical("GB_%s_ceilinglight" % name, (0, 0, h - 0.4), "#ffd9a8", 120 if night else 60, 0.6, "POINT"))
    root = _place(parts, (x, y, z), 0)
    spot(name + "_center", (x, y, z), 180)
    spot(name + "_window", (x + w * 0.2, y + d / 2 - 0.9, z), 0)
    return root


def furniture(kind, pos, face=0.0, color=None):
    """bed, table, chair, sofa, tv, lamp, shelf, rug, fridge, counter, desk, plant."""
    c = color
    p = []
    if kind == "bed":
        p = [box("GB_bedframe", (1.5, 2.2, 0.45), (0, 0, 0), mats.wood("#7a5233"), "GB_World", origin="bottom"),
             box("GB_mattress", (1.4, 2.0, 0.22), (0, 0, 0.45), mats.plastic("#f4f4f4"), "GB_World", bevel=0.06, origin="bottom"),
             box("GB_blanket", (1.45, 1.3, 0.12), (0, -0.35, 0.6), mats.plastic(c or "#3d6bff"), "GB_World", bevel=0.05, origin="bottom"),
             box("GB_pillow", (0.9, 0.4, 0.15), (0, 0.75, 0.66), mats.plastic("#ffffff"), "GB_World", bevel=0.06, origin="bottom"),
             box("GB_headboard", (1.5, 0.1, 1.0), (0, 1.1, 0), mats.wood("#6b4a2b"), "GB_World", origin="bottom")]
    elif kind in ("table", "desk"):
        p = [box("GB_tabletop", (1.6 if kind == "table" else 1.4, 0.9 if kind == "table" else 0.7, 0.08), (0, 0, 0.78), mats.wood(c or "#8a5a33"), "GB_World", origin="bottom")]
        for sx in (-1, 1):
            for sy in (-1, 1):
                p.append(box("GB_tableleg", (0.07, 0.07, 0.78), (sx * 0.7, sy * 0.35, 0), mats.wood("#6b4a2b"), "GB_World", origin="bottom"))
    elif kind == "chair":
        m = mats.wood(c or "#7a5233")
        p = [box("GB_chairseat", (0.5, 0.5, 0.06), (0, 0, 0.46), m, "GB_World", origin="bottom"),
             box("GB_chairback", (0.5, 0.06, 0.55), (0, 0.22, 0.52), m, "GB_World", origin="bottom")]
        for sx in (-1, 1):
            for sy in (-1, 1):
                p.append(box("GB_chairleg", (0.05, 0.05, 0.46), (sx * 0.2, sy * 0.2, 0), m, "GB_World", origin="bottom"))
    elif kind == "sofa":
        m = mats.plastic(c or "#6b7a8f")
        p = [box("GB_sofabase", (2.2, 0.9, 0.45), (0, 0, 0), m, "GB_World", bevel=0.08, origin="bottom"),
             box("GB_sofaback", (2.2, 0.25, 0.55), (0, 0.33, 0.45), m, "GB_World", bevel=0.08, origin="bottom")]
        for sx in (-1, 1):
            p.append(box("GB_sofaarm", (0.25, 0.9, 0.35), (sx * 1.0, 0, 0.45), m, "GB_World", bevel=0.08, origin="bottom"))
    elif kind == "tv":
        p = [box("GB_tvstand", (1.6, 0.45, 0.5), (0, 0, 0), mats.wood("#3b2a1d"), "GB_World", origin="bottom"),
             box("GB_tv", (1.4, 0.07, 0.8), (0, 0, 0.6), mats.plain("#111111", 0.3), "GB_World", origin="bottom"),
             box("GB_tvscreen", (1.32, 0.02, 0.72), (0, -0.04, 0.64), mats.emissive("#9fc3ff", 3.0), "GB_World", origin="bottom")]
    elif kind == "lamp":
        p = [cylinder("GB_lampstand", 0.04, 1.5, 8, (0, 0, 0), mats.plain("#2b2e33", 0.4, 0.8), "GB_World"),
             cylinder("GB_lampshade", 0.3, 0.35, 16, (0, 0, 1.4), mats.emissive("#ffe2b8", 2.5), "GB_World", r2=0.18),
             practical("GB_lamplight", (0, 0, 1.5), "#ffcf96", 40, 0.2)]
    elif kind == "shelf":
        m = mats.wood(c or "#7a5233")
        p = [box("GB_shelf", (1.2, 0.35, 1.8), (0, 0, 0), m, "GB_World", origin="bottom")]
        R = rng(int(pos[0] * 10 + pos[1]))
        for k in range(3):
            for j in range(5):
                p.append(box("GB_book", (0.12, 0.25, R.uniform(0.25, 0.4)), (-0.45 + j * 0.2, -0.02, 0.15 + k * 0.55), mats.plastic(R.choice(["#c0392b", "#2980b9", "#27ae60", "#f39c12", "#8e44ad"])), "GB_World", origin="bottom"))
    elif kind == "rug":
        p = [box("GB_rug", (2.4, 1.6, 0.02), (0, 0, 0.0), mats.textured("rug_" + (c or "a"), c or "#a33b3b", "#d9a066", 6, 0.95, 0.1), "GB_World", origin="bottom")]
    elif kind == "fridge":
        p = [box("GB_fridge", (0.8, 0.75, 1.9), (0, 0, 0), mats.plain("#e8ecef", 0.25), "GB_World", bevel=0.04, origin="bottom")]
    elif kind == "counter":
        p = [box("GB_counter", (2.4, 0.7, 0.9), (0, 0, 0), mats.wood("#e8e0d0"), "GB_World", origin="bottom"),
             box("GB_countertop", (2.45, 0.75, 0.05), (0, 0, 0.9), mats.plain("#2b2e33", 0.3), "GB_World", origin="bottom")]
    elif kind == "plant":
        p = [cylinder("GB_pot", 0.22, 0.4, 12, (0, 0, 0), mats.plastic("#b5651d"), "GB_World", r2=0.28)]
        R = rng(int(pos[0] * 3 + pos[1]))
        p.append(_blob("GB_plantleaves", 0.4, (0, 0, 0.7), mats.textured("bush", "#3f6b2a", "#6a9a3a", scale=4, bump=0.5), R))
    root = _place(p, pos, face)
    return root


def hills(L=100, seed=2, color_low="#4f6b2c"):
    """Rolling hills ring far around the town so wide shots never show the ground edge."""
    me_size = 1400
    g = plane("GB_hills", (me_size, me_size), (0, 0, -0.05), mats.terrain_mat(color_low, "#7d8a45", "#6b6a50", "#eef2f6", snow=1.1), "GB_World", subdiv=120)
    tx = bpy.data.textures.get("GB_hillnoise") or bpy.data.textures.new("GB_hillnoise", "CLOUDS")
    tx.noise_scale = 1.4
    tx.noise_depth = 3
    vg = g.vertex_groups.new(name="far")
    import mathutils
    for v in g.data.vertices:
        r = math.hypot(v.co.x, v.co.y)
        w = max(0.0, min(1.0, (r - L * 0.9) / (L * 1.6)))
        vg.add([v.index], w, "REPLACE")
    dm = g.modifiers.new("hills", "DISPLACE")
    dm.texture = tx
    dm.texture_coords = "GLOBAL"
    dm.strength = 45
    dm.mid_level = 0.35
    dm.vertex_group = "far"
    tx.noise_scale = 160
    smooth(g, 180)
    return g


# ------------------------------------------------------------------ one-call street
def quick(houses=6, night=False, seed=4, length=None, shop_sign=None, with_cars=True):
    """A complete suburban street: road along Y, houses both sides, trees, lamps, fences, parked cars.
    Spots: street, road_walk_left/right, h1..hN (_door/_yard/_porch/_window/_side), shop_door (if shop_sign)."""
    NIGHT["on"] = night
    R = random.Random(seed)
    per_side = (houses + 1) // 2
    L = length or per_side * 16 + 30
    ground(1600)
    hills(L)
    street((0, -L / 2), (0, L / 2), 8, name="road")
    spot("street", (0, 0, 0.06), 0)
    k = 0
    for side in (-1, 1):
        for i in range(per_side):
            if k >= houses:
                break
            k += 1
            yy = -L / 2 + 20 + i * 16
            if shop_sign and k == 2:
                shop("shop", (side * 15.5, yy), face=90 if side < 0 else -90, sign=shop_sign, night=night)
                continue
            house("h%d" % k, (side * 16, yy), face=90 if side < 0 else -90, floors=R.choice([1, 1, 2]), seed=seed * 10 + k,
                  night=night, fence=R.random() < 0.6)
            tree((side * 9.5, yy + 6), kind=R.choice(["round", "round", "pine"]), seed=k)
            if R.random() < 0.7:
                bush((side * 10.5, yy - 4))
    for i in range(int(L // 22)):
        yy = -L / 2 + 10 + i * 22
        for side in (-1, 1):
            street_light((side * 5.6, yy + side * 5), face=0 if side < 0 else 180, night=night)
    if with_cars:
        for i in range(3):
            car("car%d" % i, (R.choice([-1, 1]) * 2.6, -L / 2 + 25 + i * 30), face=90 if R.random() < 0.5 else -90)
    # distant backdrop: hills and trees so wide shots never end in nothing
    for i in range(14):
        a = i / 14 * 2 * math.pi
        tree((math.cos(a) * L * 0.75, math.sin(a) * L * 0.75), kind="pine", h=R.uniform(10, 16), seed=100 + i)
    return L

"""Blocky (Roblox-style) characters with a simple pivot rig, face expressions and actions.

    mo = gb.cast.Actor("mo", kid=True, shirt="#3d6bff", pants="#2b2d42", hair="spiky", hair_color="#3a2316",
                       face="smile", jacket="#4f8cff", scarf="#d62828", acc=["spear"])
    mo.place(0, "street", face=90)        # time 0: stand on spot 'street', facing 90°
    mo.walk(1.0, 3.0, "shop_door")        # walk from t=1 to t=3
    mo.face(3.1, "shock"); mo.act(3.2, "wave", dur=1.2)

Units: metres. 1 stud = U = 0.36 m. An adult is ~5.2 U = 1.9 m tall, a kid ~0.8x.
The character faces local +Y; heading 0 = facing +Y, 90 = facing -X (counter-clockwise, degrees).
"""
import bpy, math
from mathutils import Vector
from . import mats, faces
from .util import (STATE, F, box, cylinder, sphere, empty, link, col, hexrgb, key, fcurves_of,
                   resolve, ground_z, smooth)

U = 0.36
SKIN = {"light": "#f2c9a5", "fair": "#ffd9b8", "tan": "#d9a066", "brown": "#a86b3c", "dark": "#6b4226",
        "yellow": "#f5cd30", "white": "#f4f4f4", "pale": "#e9e4dc", "grey": "#b9b9b9", "green": "#7fbf5f"}
EXPR = list(faces.EXPRESSIONS)

# pose = {pivot: (rx, ry, rz) degrees}; pivots: armL armR legL legR neck hip ; "drop" lowers the hip (U)
POSES = {
    "idle":    {},
    "wave":    {"armR": (10, -150, 0)},
    "wave2":   {"armR": (10, -128, 0)},
    "point":   {"armR": (88, 0, -8), "neck": (0, 0, -8)},
    "cheer":   {"armL": (0, 155, 0), "armR": (0, -155, 0)},
    "cheer2":  {"armL": (0, 140, 0), "armR": (0, -140, 0), "drop": -0.15},
    "shrug":   {"armL": (25, 35, 0), "armR": (25, -35, 0), "neck": (0, 12, 0)},
    "think":   {"armR": (125, -25, 0), "neck": (8, 0, 10)},
    "facepalm": {"armR": (140, -15, 0), "neck": (22, 0, 0)},
    "clap1":   {"armL": (75, 0, -30), "armR": (75, 0, 30)},
    "clap2":   {"armL": (75, 0, -12), "armR": (75, 0, 12)},
    "hands_up": {"armL": (0, 165, 0), "armR": (0, -165, 0), "neck": (-10, 0, 0)},
    "scared":  {"armL": (55, 25, -20), "armR": (55, -25, 20), "neck": (12, 0, 0), "drop": -0.2},
    "crossed": {"armL": (80, 0, -45), "armR": (85, 0, 45)},
    "hips":    {"armL": (10, 40, 0), "armR": (10, -40, 0)},
    "reach":   {"armL": (95, 0, -5), "armR": (95, 0, 5)},
    "throw_a": {"armR": (-120, -20, 0), "hip": (0, 0, 20), "legL": (25, 0, 0), "legR": (-20, 0, 0)},
    "throw_b": {"armR": (105, 0, 0), "hip": (10, 0, -15), "legL": (-20, 0, 0), "legR": (25, 0, 0)},
    "punch":   {"armR": (95, 0, 5), "armL": (40, 0, 0), "hip": (0, 0, -15)},
    "kneel":   {"legL": (95, 0, 0), "legR": (0, 0, 0), "drop": -0.95, "hip": (10, 0, 0)},
    "slam_a":  {"armL": (0, 160, 0), "armR": (0, -160, 0), "drop": -0.3},
    "slam_b":  {"armL": (70, 0, 0), "armR": (70, 0, 0), "legL": (100, 0, 0), "legR": (100, 0, 0), "drop": -1.0, "hip": (55, 0, 0), "neck": (-25, 0, 0)},
    "sit":     {"legL": (90, 0, 0), "legR": (90, 0, 0), "drop": -0.98, "armL": (35, 0, 0), "armR": (35, 0, 0)},
    "lie":     {"hip": (-90, 0, 0), "drop": -1.6, "armL": (0, 15, 0), "armR": (0, -15, 0)},
    "lie_face": {"hip": (90, 0, 0), "drop": -1.6, "armL": (0, 15, 0), "armR": (0, -15, 0)},
    "dance1":  {"armL": (0, 120, 0), "armR": (40, -30, 0), "hip": (0, 10, 10), "legL": (20, 0, 0)},
    "dance2":  {"armL": (40, 30, 0), "armR": (0, -120, 0), "hip": (0, -10, -10), "legR": (20, 0, 0)},
    "laugh1":  {"armL": (30, 0, 0), "armR": (30, 0, 0), "hip": (12, 0, 0), "neck": (-15, 0, 0)},
    "laugh2":  {"armL": (35, 0, 0), "armR": (35, 0, 0), "hip": (18, 0, 0), "neck": (-5, 0, 0)},
    "look_down": {"neck": (28, 0, 0)},
    "look_up": {"neck": (-25, 0, 0)},
    "hold":    {"armR": (60, 0, 0)},
    "carry":   {"armL": (70, 0, -10), "armR": (70, 0, 10)},
    "salute":  {"armR": (140, -60, 0)},
    "bow":     {"hip": (45, 0, 0), "neck": (15, 0, 0)},
    "guard":   {"armR": (25, 0, 0), "armL": (70, 0, -20)},
    "fist_up": {"armR": (0, -170, 0)},
}

ACTIONS = {
    # name: list of (pose, time fraction 0..1) ; the action returns to idle at the end unless hold=True
    "wave":     [("wave", 0.12), ("wave2", 0.3), ("wave", 0.48), ("wave2", 0.66), ("wave", 0.84)],
    "point":    [("point", 0.15)],
    "cheer":    [("cheer", 0.12), ("cheer2", 0.4), ("cheer", 0.65), ("cheer2", 0.85)],
    "shrug":    [("shrug", 0.25)],
    "think":    [("think", 0.2)],
    "facepalm": [("facepalm", 0.2)],
    "clap":     [("clap1", 0.1), ("clap2", 0.22), ("clap1", 0.34), ("clap2", 0.46), ("clap1", 0.58), ("clap2", 0.7), ("clap1", 0.82)],
    "hands_up": [("hands_up", 0.15)],
    "scared":   [("scared", 0.12)],
    "crossed":  [("crossed", 0.2)],
    "hips":     [("hips", 0.2)],
    "reach":    [("reach", 0.25)],
    "throw":    [("throw_a", 0.35), ("throw_b", 0.55)],
    "punch":    [("punch", 0.3)],
    "kneel":    [("kneel", 0.3)],
    "slam":     [("slam_a", 0.3), ("slam_b", 0.5)],
    "dance":    [("dance1", 0.12), ("dance2", 0.3), ("dance1", 0.48), ("dance2", 0.66), ("dance1", 0.84)],
    "laugh":    [("laugh1", 0.12), ("laugh2", 0.3), ("laugh1", 0.48), ("laugh2", 0.66), ("laugh1", 0.84)],
    "look_down": [("look_down", 0.2)],
    "look_up":  [("look_up", 0.2)],
    "salute":   [("salute", 0.2)],
    "bow":      [("bow", 0.3)],
    "guard":    [("guard", 0.15)],
    "fist_up":  [("fist_up", 0.15)],
    "carry":    [("carry", 0.15)],
    "hold":     [("hold", 0.15)],
}
PIVOTS = ("armL", "armR", "legL", "legR", "neck", "hip")


def _face_material(skin, glasses=False, beard=None, blush=False, freckles=False):
    name = "GB_face_%s_%d_%s_%d" % (skin, int(bool(glasses)), beard if isinstance(beard, str) else int(bool(beard)), int(bool(blush)))
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    N, L = nt.nodes, nt.links
    bsdf = N.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.45
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    r = 0.62 * U
    h = 1.2 * U
    # u = x/(2r)+0.5 ; v = z/h
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY_ADD"
    mu.inputs[1].default_value = 1.0 / (2 * r); mu.inputs[2].default_value = 0.5
    L.new(sep.outputs["X"], mu.inputs[0])
    mv = N.new("ShaderNodeMath"); mv.operation = "MULTIPLY"
    mv.inputs[1].default_value = 1.0 / h
    L.new(sep.outputs["Z"], mv.inputs[0])
    cmb = N.new("ShaderNodeCombineXYZ")
    L.new(mu.outputs[0], cmb.inputs["X"])
    L.new(mv.outputs[0], cmb.inputs["Y"])
    front = N.new("ShaderNodeMath"); front.operation = "GREATER_THAN"
    front.inputs[1].default_value = 0.0
    L.new(sep.outputs["Y"], front.inputs[0])
    attr = N.new("ShaderNodeAttribute")
    attr.attribute_type = "OBJECT"
    attr.attribute_name = "gb_face"
    col_sock = None
    skin_rgb = N.new("ShaderNodeRGB")
    skin_rgb.outputs[0].default_value = hexrgb(SKIN.get(skin, skin))
    col_sock = skin_rgb.outputs[0]
    for i, ex in enumerate(EXPR):
        im = faces.image(ex, glasses=glasses, beard=beard, blush=blush, freckles=freckles)
        tx = N.new("ShaderNodeTexImage")
        tx.image = im
        tx.extension = "CLIP"
        tx.interpolation = "Cubic"
        L.new(cmb.outputs[0], tx.inputs["Vector"])
        eq = N.new("ShaderNodeMath"); eq.operation = "COMPARE"
        eq.inputs[1].default_value = float(i)
        eq.inputs[2].default_value = 0.5
        L.new(attr.outputs["Fac"], eq.inputs[0])
        f1 = N.new("ShaderNodeMath"); f1.operation = "MULTIPLY"
        L.new(eq.outputs[0], f1.inputs[0])
        L.new(tx.outputs["Alpha"], f1.inputs[1])
        f2 = N.new("ShaderNodeMath"); f2.operation = "MULTIPLY"
        L.new(f1.outputs[0], f2.inputs[0])
        L.new(front.outputs[0], f2.inputs[1])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"
        L.new(f2.outputs[0], mx.inputs["Factor"])
        L.new(col_sock, mx.inputs[6])
        L.new(tx.outputs["Color"], mx.inputs[7])
        col_sock = mx.outputs[2]
    L.new(col_sock, bsdf.inputs["Base Color"])
    o = N.new("ShaderNodeOutputMaterial")
    L.new(bsdf.outputs[0], o.inputs["Surface"])
    m.diffuse_color = hexrgb(SKIN.get(skin, skin))
    return m


class Actor:
    """A blocky character. All timing in seconds; all positions in metres (or spot names)."""

    def __init__(self, name, kid=False, skin="light", shirt="#3d6bff", pants="#2b2d42", shoes="#1d1d24",
                 sleeves="short", hair="short", hair_color="#3a2316", hat=None, hat_color=None, face="smile",
                 glasses=False, beard=None, blush=False, freckles=False, jacket=None, scarf=None, acc=(),
                 height=1.0, width=1.0, head_scale=1.0, belt=None, cape=None, team=None, hidden=True, collection=None):
        self.name = name
        self.kid = kid
        self.coll = col(collection or ("GB_Cast_" + name))
        s = (0.8 if kid else 1.0) * height
        self.scale = s
        hs = head_scale * (1.12 if kid else 1.0)
        skin_c = SKIN.get(skin, skin)
        m_skin = mats.plastic(skin_c)
        m_shirt = mats.plastic(shirt)
        m_pants = mats.plastic(pants)
        m_shoes = mats.plastic(shoes)
        C = self.coll
        self.root = empty("GB_%s_root" % name, (0, 0, 0), C, 0.5, "CIRCLE")
        self.root.rotation_mode = "XYZ"
        self.hip = empty("GB_%s_hip" % name, (0, 0, 2 * U * s), C, 0.3)
        self.hip.parent = self.root
        w = width
        # torso (origin at hip pivot)
        torso = box("GB_%s_torso" % name, (2 * U * s * w, 1 * U * s, 2 * U * s), (0, 0, 0), m_shirt, C, bevel=0.05 * U, origin="bottom")
        torso.parent = self.hip
        self.parts = [torso]
        if jacket:
            jk = box("GB_%s_jacket" % name, (2.14 * U * s * w, 1.14 * U * s, 1.9 * U * s), (0, 0, 0.08 * U * s), _puffer(jacket), C, bevel=0.12 * U, origin="bottom")
            jk.parent = self.hip
            zp = box("GB_%s_zip" % name, (0.05 * U, 0.02, 1.8 * U * s), (0, 0.58 * U * s, 0.12 * U * s), mats.plastic("#d9d9d9"), C, origin="bottom")
            zp.parent = self.hip
            self.parts += [jk, zp]
        if belt:
            bt = box("GB_%s_belt" % name, (2.06 * U * s * w, 1.06 * U * s, 0.22 * U * s), (0, 0, 0.0), mats.plastic(belt), C, origin="bottom")
            bt.parent = self.hip
        # legs (pivot at hip joints)
        self.legL = empty("GB_%s_legL" % name, (-0.5 * U * s * w, 0, 0), C, 0.15); self.legL.parent = self.hip
        self.legR = empty("GB_%s_legR" % name, (0.5 * U * s * w, 0, 0), C, 0.15); self.legR.parent = self.hip
        for piv in (self.legL, self.legR):
            lg = box(piv.name + "_m", (0.98 * U * s * w, 1 * U * s, 1.55 * U * s), (0, 0, -1.55 * U * s), m_pants, C, bevel=0.04 * U, origin="bottom")
            lg.parent = piv
            sh = box(piv.name + "_shoe", (1.0 * U * s * w, 1.04 * U * s, 0.45 * U * s), (0, 0.02 * U, -2.0 * U * s), m_shoes, C, bevel=0.06 * U, origin="bottom")
            sh.parent = piv
        # arms (pivot at shoulders)
        self.armL = empty("GB_%s_armL" % name, (-1.5 * U * s * w, 0, 1.75 * U * s), C, 0.15); self.armL.parent = self.hip
        self.armR = empty("GB_%s_armR" % name, (1.5 * U * s * w, 0, 1.75 * U * s), C, 0.15); self.armR.parent = self.hip
        sleeve_mat = _puffer(jacket) if jacket else m_shirt
        for piv in (self.armL, self.armR):
            if sleeves == "long" or jacket:
                a1 = box(piv.name + "_m", (0.98 * U * s, 1 * U * s, 1.75 * U * s), (0, 0, -1.75 * U * s), sleeve_mat, C, bevel=0.05 * U, origin="bottom")
                hand = box(piv.name + "_hand", (0.9 * U * s, 0.9 * U * s, 0.25 * U * s), (0, 0, -2.0 * U * s), m_skin, C, bevel=0.05 * U, origin="bottom")
                a1.parent = piv; hand.parent = piv
            elif sleeves == "none":
                a1 = box(piv.name + "_m", (0.98 * U * s, 1 * U * s, 2.0 * U * s), (0, 0, -2.0 * U * s), m_skin, C, bevel=0.05 * U, origin="bottom")
                a1.parent = piv
            else:
                a1 = box(piv.name + "_m", (1.0 * U * s, 1.02 * U * s, 0.8 * U * s), (0, 0, -0.8 * U * s), m_shirt, C, bevel=0.05 * U, origin="bottom")
                a2 = box(piv.name + "_low", (0.96 * U * s, 0.96 * U * s, 1.2 * U * s), (0, 0, -2.0 * U * s), m_skin, C, bevel=0.05 * U, origin="bottom")
                a1.parent = piv; a2.parent = piv
        # neck + head
        self.neck = empty("GB_%s_neck" % name, (0, 0, 2 * U * s), C, 0.15); self.neck.parent = self.hip
        r = 0.62 * U
        self.head = cylinder("GB_%s_head" % name, r=r, h=1.2 * U, n=32, loc=(0, 0, 0.02 * U), mat=_face_material(skin, glasses, beard, blush, freckles), collection=C, bevel=0.22 * U)
        self.head.scale = (hs * s, hs * s, hs * s)
        self.head.parent = self.neck
        self.head["gb_face"] = float(EXPR.index(face) if face in EXPR else 1)
        top = 1.22 * U * hs * s
        self._hair(hair, hair_color, hs * s, top, C)
        if hat:
            self._hat(hat, hat_color or hair_color, hs * s, top, C)
        if scarf:
            sc = cylinder("GB_%s_scarf" % name, r=0.75 * U * s, h=0.32 * U * s, n=24, loc=(0, 0, -0.18 * U * s), mat=mats.plastic(scarf), collection=C, bevel=0.06 * U)
            sc.scale = (1.25 * w, 0.85, 1)
            sc.parent = self.neck
            tail = box("GB_%s_scarftail" % name, (0.35 * U * s, 0.12 * U * s, 1.2 * U * s), (0.3 * U * s, 0.62 * U * s, -1.2 * U * s), mats.plastic(scarf), C, bevel=0.04 * U, origin="bottom")
            tail.parent = self.neck
        if cape:
            cp = box("GB_%s_cape" % name, (2.1 * U * s, 0.08 * U, 2.6 * U * s), (0, -0.62 * U * s, -0.7 * U * s), mats.plastic(cape), C, bevel=0.02, origin="bottom")
            cp.rotation_euler.x = math.radians(-6)
            cp.parent = self.hip
        for a in acc or ():
            self._accessory(a, s, C, team)
        self.state = {"pos": Vector((0, 0, 0)), "face": 0.0}
        self.hidden = hidden
        if hidden:
            self.root.scale = (0, 0, 0)
            key(self.root, "scale", 0, (0, 0, 0), interp="CONSTANT")
        key(self.head, '["gb_face"]', 0, interp="CONSTANT")
        self._pose_key(0, {})
        STATE["actors"][name] = self

    # ------------------------------------------------------------------ build helpers
    def _hair(self, style, color, hs, top, C):
        if style in (None, "bald", "none"):
            return
        m = mats.plastic(color)
        r = 0.66 * U * hs
        parts = []
        if style in ("short", "spiky", "messy", "bun", "long", "ponytail", "swoop", "mohawk"):
            cap = sphere("GB_%s_hair" % self.name, r=r * 1.03, loc=(0, -0.03 * U, top * 0.86), mat=m, collection=C, scale=(1, 1, 0.5))
            parts.append(cap)
            back = box("GB_%s_hairback" % self.name, (2 * r * 0.9, r * 0.5, top * 0.62), (0, -r * 0.72, top * 0.3), m, C, bevel=0.1 * U, origin="bottom")
            parts.append(back)
            fringe = box("GB_%s_fringe" % self.name, (2 * r * 0.86, r * 0.3, top * 0.12), (0, r * 0.82, top * 0.86), m, C, bevel=0.05 * U, origin="bottom")
            fringe.rotation_euler.x = math.radians(-18)
            parts.append(fringe)
        if style == "spiky":
            for i, (x, y, rz, rx) in enumerate([(-0.3, 0.2, 20, 25), (0, 0.25, 0, 30), (0.3, 0.2, -20, 25), (-0.25, -0.15, 25, -10), (0.25, -0.15, -25, -10), (0, -0.05, 0, 5)]):
                c = cylinder("GB_%s_spike%d" % (self.name, i), r=0.22 * U * hs, r2=0.0, h=0.55 * U * hs, n=10, loc=(x * U * hs, y * U * hs, top * 0.86), mat=m, collection=C)
                c.rotation_euler = (math.radians(rx), math.radians(rz), 0)
                parts.append(c)
        if style == "messy":
            for i, (x, y, rz) in enumerate([(-0.35, 0.1, 30), (0.3, 0.05, -25), (0.05, -0.2, 10), (-0.1, 0.3, -15)]):
                b = box("GB_%s_tuft%d" % (self.name, i), (0.35 * U * hs, 0.35 * U * hs, 0.3 * U * hs), (x * U * hs, y * U * hs, top * 0.9), m, C, bevel=0.06 * U)
                b.rotation_euler = (math.radians(15), math.radians(rz), math.radians(rz))
                parts.append(b)
        if style == "mohawk":
            b = box("GB_%s_mohawk" % self.name, (0.25 * U * hs, 1.2 * U * hs, 0.5 * U * hs), (0, 0, top * 0.95), m, C, bevel=0.08 * U)
            parts.append(b)
        if style == "bun":
            parts.append(sphere("GB_%s_bun" % self.name, r=0.32 * U * hs, loc=(0, -0.3 * U * hs, top * 1.02), mat=m, collection=C))
        if style == "ponytail":
            t = box("GB_%s_tail" % self.name, (0.3 * U * hs, 0.3 * U * hs, 1.0 * U * hs), (0, -r * 0.95, top * 0.1), m, C, bevel=0.1 * U, origin="bottom")
            parts.append(t)
        if style == "long":
            parts.append(box("GB_%s_long" % self.name, (2 * r * 1.02, r * 0.55, top * 1.25), (0, -r * 0.6, -top * 0.55), m, C, bevel=0.1 * U, origin="bottom"))
            for sx in (-1, 1):
                parts.append(box("GB_%s_side%d" % (self.name, sx), (r * 0.25, r * 1.2, top * 0.9), (sx * r * 0.98, -r * 0.05, -top * 0.15), m, C, bevel=0.06 * U, origin="bottom"))
        if style == "afro":
            parts.append(sphere("GB_%s_afro" % self.name, r=r * 1.45, loc=(0, -0.08 * U, top * 0.82), mat=m, collection=C, scale=(1.05, 1.0, 0.9)))
        if style == "white_puff":
            parts.append(sphere("GB_%s_puff" % self.name, r=r * 1.15, loc=(0, -0.05 * U, top * 0.78), mat=m, collection=C, scale=(1.05, 1.05, 0.75)))
        for p in parts:
            p.parent = self.neck

    def _hat(self, style, color, hs, top, C):
        m = mats.plastic(color)
        r = 0.68 * U * hs
        parts = []
        if style == "cap":
            parts.append(sphere("GB_%s_cap" % self.name, r=r * 1.02, loc=(0, 0, top * 0.72), mat=m, collection=C, scale=(1, 1, 0.55)))
            parts.append(box("GB_%s_brim" % self.name, (r * 1.5, r * 0.9, 0.06 * U), (0, r * 1.05, top * 0.78), m, C, bevel=0.02))
        elif style == "beanie":
            parts.append(sphere("GB_%s_beanie" % self.name, r=r * 1.06, loc=(0, 0, top * 0.68), mat=m, collection=C, scale=(1, 1, 0.75)))
        elif style == "helmet":
            parts.append(cylinder("GB_%s_helm" % self.name, r=r * 1.08, h=top * 1.12, n=32, loc=(0, 0, -top * 0.05), mat=mats.plain("#b8bec7", 0.3, 0.9), collection=C, bevel=0.12 * U))
            parts.append(box("GB_%s_visor" % self.name, (r * 1.3, 0.05, 0.08 * U), (0, r * 1.08, top * 0.6), mats.plain("#111111", 0.6), C))
            parts.append(box("GB_%s_plume" % self.name, (0.12 * U, r * 1.6, 0.5 * U), (0, -0.1 * U, top * 1.1), m, C, bevel=0.06 * U))
        elif style == "crown":
            gold = mats.plain("#e3b23c", 0.25, 1.0)
            parts.append(cylinder("GB_%s_crown" % self.name, r=r * 0.95, h=0.3 * U, n=24, loc=(0, 0, top * 0.92), mat=gold, collection=C, cap=False))
            for i in range(6):
                a = i * math.pi / 3
                parts.append(cylinder("GB_%s_crownspike%d" % (self.name, i), r=0.1 * U, r2=0.0, h=0.25 * U, n=8, loc=(r * 0.95 * math.cos(a), r * 0.95 * math.sin(a), top * 0.92 + 0.3 * U), mat=gold, collection=C))
        elif style == "hood":
            parts.append(sphere("GB_%s_hood" % self.name, r=r * 1.25, loc=(0, -0.15 * U, top * 0.55), mat=m, collection=C, scale=(1, 1.05, 0.95)))
        elif style == "top_hat":
            parts.append(cylinder("GB_%s_tophat" % self.name, r=r * 0.8, h=0.9 * U, n=24, loc=(0, 0, top * 0.95), mat=m, collection=C))
            parts.append(cylinder("GB_%s_tophatbrim" % self.name, r=r * 1.25, h=0.06 * U, n=24, loc=(0, 0, top * 0.95), mat=m, collection=C))
        elif style == "wizard":
            parts.append(cylinder("GB_%s_wiz" % self.name, r=r * 1.1, r2=0.02, h=1.6 * U, n=24, loc=(0, 0, top * 0.85), mat=m, collection=C))
        elif style == "headband":
            parts.append(cylinder("GB_%s_band" % self.name, r=r * 0.98, h=0.18 * U, n=24, loc=(0, 0, top * 0.72), mat=m, collection=C))
        for p in parts:
            p.parent = self.neck

    def _accessory(self, kind, s, C, team):
        tc = team or "#c0392b"
        if kind in ("spear", "sword", "staff", "torch", "banner"):
            hand = Vector((0, 0.1 * U, -2.0 * U * s))
            if kind == "spear":
                pole = cylinder("GB_%s_spear" % self.name, r=0.05 * U, h=5.5 * U, n=8, loc=(0, 0, -1.6 * U), mat=mats.wood("#6b4a2b"), collection=C)
                tip = cylinder("GB_%s_spearTip" % self.name, r=0.14 * U, r2=0.0, h=0.6 * U, n=4, loc=(0, 0, 3.9 * U), mat=mats.plain("#c9ced6", 0.25, 1.0), collection=C)
                parts = [pole, tip]
            elif kind == "sword":
                parts = [box("GB_%s_blade" % self.name, (0.12 * U, 0.04 * U, 2.6 * U), (0, 0, 0.2 * U), mats.plain("#d5dae0", 0.2, 1.0), C, origin="bottom"),
                         box("GB_%s_guard" % self.name, (0.7 * U, 0.15 * U, 0.12 * U), (0, 0, 0.15 * U), mats.plain("#e3b23c", 0.3, 1.0), C)]
            elif kind == "staff":
                parts = [cylinder("GB_%s_staff" % self.name, r=0.07 * U, h=5.0 * U, n=8, loc=(0, 0, -1.5 * U), mat=mats.wood("#5a3b22"), collection=C),
                         sphere("GB_%s_orb" % self.name, r=0.3 * U, loc=(0, 0, 3.6 * U), mat=mats.emissive("#7fd3ff", 6), collection=C)]
            elif kind == "torch":
                parts = [cylinder("GB_%s_torch" % self.name, r=0.08 * U, h=1.6 * U, n=8, loc=(0, 0, -0.4 * U), mat=mats.wood("#5a3b22"), collection=C),
                         sphere("GB_%s_flame" % self.name, r=0.25 * U, loc=(0, 0, 1.35 * U), mat=mats.emissive("#ff8a2a", 25), collection=C, scale=(1, 1, 1.6))]
            else:  # banner
                pole = cylinder("GB_%s_bpole" % self.name, r=0.05 * U, h=7 * U, n=8, loc=(0, 0, -1.6 * U), mat=mats.wood("#6b4a2b"), collection=C)
                fl = box("GB_%s_flag" % self.name, (0.05, 1.6 * U, 2.4 * U), (0, 0.85 * U, 3.0 * U), mats.flag(tc, "#f1c40f"), C, origin="bottom")
                parts = [pole, fl]
            grip = empty("GB_%s_grip_%s" % (self.name, kind), hand, C, 0.1)
            grip.parent = self.armR
            for p in parts:
                p.parent = grip
        elif kind == "shield":
            sh = cylinder("GB_%s_shield" % self.name, r=0.9 * U, h=0.15 * U, n=24, loc=(0, 0, 0), mat=mats.plastic(tc), collection=C, bevel=0.04 * U)
            sh.rotation_euler.y = math.radians(90)
            sh.location = (-0.6 * U, 0.1 * U, -1.2 * U * s)
            sh.parent = self.armL
        elif kind == "backpack":
            bp = box("GB_%s_pack" % self.name, (1.5 * U * s, 0.7 * U * s, 1.6 * U * s), (0, -0.85 * U * s, 0.2 * U * s), mats.plastic(tc), C, bevel=0.15 * U, origin="bottom")
            bp.parent = self.hip
        elif kind == "glasses3d":
            pass

    # ------------------------------------------------------------------ keyframe plumbing
    def _piv(self, n):
        return {"armL": self.armL, "armR": self.armR, "legL": self.legL, "legR": self.legR, "neck": self.neck, "hip": self.hip}[n]

    def _pose_key(self, t, pose, interp="BEZIER", drop_base=None):
        for p in PIVOTS:
            ob = self._piv(p)
            r = pose.get(p, (0, 0, 0))
            ob.rotation_euler = [math.radians(a) for a in r]
            ob.keyframe_insert("rotation_euler", frame=F(t))
        z = 2 * U * self.scale + pose.get("drop", 0.0) * U * self.scale * (1 if drop_base is None else drop_base)
        self.hip.location.z = z
        self.hip.keyframe_insert("location", index=2, frame=F(t))

    def _clear(self, t0, t1, obs=None, path=None):
        f0, f1 = F(t0) + 0.01, F(t1) - 0.01
        for ob in obs or [self._piv(p) for p in PIVOTS]:
            for fc in fcurves_of(ob):
                if path and fc.data_path != path:
                    continue
                kps = [kp for kp in fc.keyframe_points if f0 < kp.co.x < f1]
                for kp in reversed(kps):
                    fc.keyframe_points.remove(kp)

    def _root_key(self, t, pos=None, face=None, interp="BEZIER"):
        if pos is not None:
            self.root.location = pos
            self.root.keyframe_insert("location", frame=F(t))
            self.state["pos"] = Vector(pos)
        if face is not None:
            self.root.rotation_euler.z = math.radians(face)
            self.root.keyframe_insert("rotation_euler", index=2, frame=F(t))
            self.state["face"] = face
        for fc in fcurves_of(self.root):
            for kp in fc.keyframe_points:
                if abs(kp.co.x - F(t)) < 0.01:
                    kp.interpolation = interp

    def _heading_to(self, target_pos):
        d = Vector(target_pos) - self.state["pos"]
        if d.length < 1e-4:
            return self.state["face"]
        a = math.degrees(math.atan2(-d.x, d.y))
        # unwrap near current heading so turns take the short way
        cur = self.state["face"]
        while a - cur > 180:
            a -= 360
        while a - cur < -180:
            a += 360
        return a

    # ------------------------------------------------------------------ public actions
    def show(self, t):
        self.root.scale = (1, 1, 1)
        key(self.root, "scale", t, interp="CONSTANT")
        self.hidden = False

    def hide(self, t):
        self.root.scale = (0, 0, 0)
        key(self.root, "scale", t, interp="CONSTANT")
        self.hidden = True

    def place(self, t, where, face=None, h=0.0, base=None):
        """Stand at a spot / [x,y] / [x,y,z] / actor name from time t (cut, no movement)."""
        p = resolve(where)
        if isinstance(where, str) and where in STATE["spots"] and face is None:
            face = STATE["spots"][where][1]
        if isinstance(where, dict) and where.get("spot") in STATE["spots"] and face is None:
            face = STATE["spots"][where["spot"]][1]
        if isinstance(face, str):
            face = self._face_toward(p, face)
        p = Vector((p.x, p.y, p.z + h))
        self._root_key(max(t - 1 / 30, 0), self.state["pos"] if t > 0 else p, interp="CONSTANT")
        self._root_key(t, p, face if face is not None else self.state["face"], interp="CONSTANT")
        if self.hidden:
            self.show(t)
        if base:
            self.base(t, base)
        return self

    def _face_toward(self, p, target):
        d = resolve(target) - p
        return math.degrees(math.atan2(-d.x, d.y))

    def turn(self, t, to, dur=0.4):
        if isinstance(to, (int, float)):
            a = float(to)
        elif to == "back":
            a = self.state["face"] + 180
        else:
            a = self._heading_to(resolve(to))
        self._root_key(t, face=self.state["face"], interp="BEZIER")
        self._root_key(t + dur, face=a, interp="BEZIER")
        return self

    def walk(self, t0, t1, to, style="walk", face=None):
        """Walk/run/sneak from the current place to `to` between t0 and t1 (legs swing in sync)."""
        start = self.state["pos"].copy()
        end = resolve(to)
        if isinstance(to, (str, dict)) and not (isinstance(to, str) and to in STATE["actors"]):
            pass
        head = self._heading_to(end)
        dist = (end - start).length
        dur = max(t1 - t0, 0.2)
        self._clear(t0, t1)
        # face the way we walk (quick turn), then move
        self._root_key(t0, start, self.state["face"], interp="LINEAR")
        self._root_key(min(t0 + 0.25, t1), face=head, interp="LINEAR")
        self.root.location = end
        self.root.keyframe_insert("location", frame=F(t1))
        self.state["pos"] = end.copy()
        speed = {"walk": 1.0, "run": 1.7, "sneak": 0.6, "march": 1.1}.get(style, 1.0)
        amp = {"walk": 32, "run": 55, "sneak": 18, "march": 38}.get(style, 32)
        arm = {"walk": 28, "run": 60, "sneak": 12, "march": 45}.get(style, 28)
        lean = {"walk": 3, "run": 12, "sneak": 8, "march": 0}.get(style, 3)
        steps_per_s = 2.0 * speed if dist / dur > 0.3 else 0.0
        if steps_per_s == 0:
            return self
        period = 1.0 / steps_per_s * 2
        t = t0
        ph = 0
        while t < t1 - 1e-3:
            sgn = 1 if ph % 2 == 0 else -1
            pose = {"legL": (amp * sgn, 0, 0), "legR": (-amp * sgn, 0, 0),
                    "armL": (-arm * sgn, 0, 0), "armR": (arm * sgn, 0, 0),
                    "hip": (lean, 0, 3 * sgn), "drop": -0.05}
            if style == "sneak":
                pose.update({"armL": (40, 0, 0), "armR": (40, 0, 0), "drop": -0.3})
            self._pose_key(t + period / 4, pose)
            mid = dict(pose)
            mid.update({"legL": (0, 0, 0), "legR": (0, 0, 0), "drop": 0.04 if style != "sneak" else -0.25})
            if t + period / 2 < t1:
                self._pose_key(t + period / 2, {k: v for k, v in mid.items() if k in ("drop", "hip") or k.startswith("arm")})
            t += period / 2
            ph += 1
        self._pose_key(t1, {})
        if face is not None:
            self.turn(t1, face, 0.35)
        return self

    def run(self, t0, t1, to, face=None):
        return self.walk(t0, t1, to, "run", face)

    def act(self, t, name, dur=None, hold=False):
        """Play a named action (wave, point, cheer, clap, throw, slam, kneel, dance, laugh, …)."""
        if name in ("sit", "lie", "lie_face", "idle"):
            return self.base(t, name)
        seq = ACTIONS.get(name) or [(name, 0.2)]
        dur = dur or {"wave": 1.6, "clap": 1.4, "dance": 2.0, "laugh": 1.6, "cheer": 1.6, "throw": 0.9, "slam": 1.0, "punch": 0.6}.get(name, 1.2)
        self._clear(t, t + dur)
        self._pose_key(t, self._cur_base())
        for pose, frac in seq:
            self._pose_key(t + frac * dur, dict(POSES[pose], **({"drop": POSES[pose].get("drop", 0)})))
        if not hold:
            self._pose_key(t + dur, self._cur_base())
        return self

    def _cur_base(self):
        return POSES.get(getattr(self, "_base", "idle"), {})

    def base(self, t, name="idle", dur=0.4):
        """Change the resting pose: idle, sit, lie, lie_face, kneel."""
        self._base = name
        self._pose_key(t, {} if name != "idle" else {})
        self._pose_key(t + dur, POSES.get(name, {}))
        return self

    def face(self, t, expr):
        """Change the face expression at time t (smile, happy, laugh, shock, scared, angry, sad, cry, …)."""
        self.head["gb_face"] = float(EXPR.index(expr) if expr in EXPR else 1)
        key(self.head, '["gb_face"]', t, interp="CONSTANT")
        return self

    def look(self, t, yaw=0.0, pitch=0.0, dur=0.3):
        """Turn the head (degrees, yaw left +)."""
        self.neck.keyframe_insert("rotation_euler", frame=F(t))
        self.neck.rotation_euler = (math.radians(pitch), 0, math.radians(yaw))
        self.neck.keyframe_insert("rotation_euler", frame=F(t + dur))
        return self

    def jump(self, t, h=1.0, dur=0.6):
        p = self.state["pos"]
        self._root_key(t, p, interp="BEZIER")
        self._root_key(t + dur / 2, Vector((p.x, p.y, p.z + h)), interp="BEZIER")
        self._root_key(t + dur, p, interp="BEZIER")
        self.act(t, "cheer", dur)
        return self

    def float(self, t, h=2.0, dur=1.0):
        p = self.state["pos"]
        self._root_key(t, p)
        self._root_key(t + dur, Vector((p.x, p.y, p.z + h)))
        return self

    def land(self, t, dur=0.6):
        p = self.state["pos"]
        g = Vector((p.x, p.y, ground_z(p.x, p.y)))
        self._root_key(t, p)
        self._root_key(t + dur, g)
        return self

    def fall(self, t, back=True, dur=0.45):
        self._base = "lie" if back else "lie_face"
        self._pose_key(t, {})
        self._pose_key(t + dur, POSES[self._base])
        self.face(t, "shock")
        return self

    def getup(self, t, dur=0.6):
        self._base = "idle"
        self._pose_key(t, POSES.get("lie"))
        self._pose_key(t + dur, {})
        return self

    def spin(self, t, turns=1, dur=0.8):
        f = self.state["face"]
        self._root_key(t, face=f)
        self._root_key(t + dur, face=f + 360 * turns)
        self.state["face"] = f + 360 * turns
        return self

    def shake(self, t, dur=1.0, amount=0.04):
        p = self.state["pos"]
        n = int(dur * 15)
        for i in range(n + 1):
            off = Vector(((-1) ** i * amount, ((-1) ** (i // 2)) * amount * 0.5, 0)) if i < n else Vector()
            self._root_key(t + i * dur / n, p + off, interp="LINEAR")
        return self

    def head_pos(self):
        """World position of the head centre (for cameras), evaluated at the current frame."""
        bpy.context.view_layer.update()
        return self.head.matrix_world @ Vector((0, 0, 0.6 * U))

    def chest_pos(self):
        bpy.context.view_layer.update()
        return self.hip.matrix_world @ Vector((0, 0, 1.2 * U * self.scale))

    @property
    def height(self):
        return 5.3 * U * self.scale


def _puffer(color):
    """Puffer-jacket material: horizontal quilted bands (wave bump)."""
    name = "GB_puffer_" + color
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = hexrgb(color)
    b.inputs["Roughness"].default_value = 0.35
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.25
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    w = nt.nodes.new("ShaderNodeMath")
    w.operation = "SINE"
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 2 * math.pi / (0.42 * U)
    nt.links.new(sep.outputs["Z"], mul.inputs[0])
    nt.links.new(mul.outputs[0], w.inputs[0])
    ab = nt.nodes.new("ShaderNodeMath")
    ab.operation = "ABSOLUTE"
    nt.links.new(w.outputs[0], ab.inputs[0])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.5
    nt.links.new(ab.outputs[0], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    m.diffuse_color = hexrgb(color)
    return m


class Mover:
    """Any object or group that moves as one (vehicle, boat, dragon, falling rock)."""

    def __init__(self, name, obj_or_root):
        self.name = name
        self.root = obj_or_root
        self.state = {"pos": Vector(obj_or_root.location), "face": math.degrees(obj_or_root.rotation_euler.z)}
        STATE["movers"][name] = self
        STATE["actors"].setdefault(name, self)

    def place(self, t, where, face=None):
        p = resolve(where)
        self.root.location = p
        self.root.keyframe_insert("location", frame=F(t))
        if face is not None:
            self.root.rotation_euler.z = math.radians(face)
            self.root.keyframe_insert("rotation_euler", index=2, frame=F(t))
        self.state["pos"] = p
        return self

    def drive(self, t0, t1, to, face=None):
        start, end = self.state["pos"].copy(), resolve(to)
        self.root.location = start
        self.root.keyframe_insert("location", frame=F(t0))
        self.root.location = end
        self.root.keyframe_insert("location", frame=F(t1))
        if face is not None:
            self.root.rotation_euler.z = math.radians(face)
            self.root.keyframe_insert("rotation_euler", index=2, frame=F(t0))
        self.state["pos"] = end
        return self

    def head_pos(self):
        return self.root.matrix_world.translation + Vector((0, 0, 1.0))

    chest_pos = head_pos
    height = 2.0


def crowd(name, center, count=40, spacing=1.6, cols=8, face=0.0, team="#c0392b", look=None, seed=3, kid_ratio=0.0, acc=("spear",), jitter=0.25, hats=("helmet",)):
    """An army / crowd in formation. Builds a few unique soldiers, then instances them (fast)."""
    import random
    rnd = random.Random(seed)
    variants = []
    vcoll = col("GB_CrowdSrc_" + name)
    for i in range(4):
        a = Actor("%s_v%d" % (name, i), kid=rnd.random() < kid_ratio, skin=rnd.choice(["light", "tan", "brown", "fair"]),
                  shirt=team, pants=rnd.choice(["#2b2d42", "#3b3b3b", "#4a3b2a"]), hair=rnd.choice(["short", "messy", "spiky"]),
                  hat=rnd.choice(hats) if hats else None, hat_color=team, face=rnd.choice(["determined", "angry", "neutral"]),
                  acc=[rnd.choice(acc)] if acc else (), team=team, hidden=False, collection="GB_CrowdSrc_%s_%d" % (name, i))
        variants.append(bpy.data.collections["GB_CrowdSrc_%s_%d" % (name, i)])
        a.root.location = (0, 0, 0)
        STATE["actors"].pop(a.name, None)
    for v in variants:
        try:
            bpy.context.view_layer.layer_collection.children[v.name].exclude = True
        except Exception:
            pass
    out = col("GB_Crowd_" + name)
    c = resolve(center)
    rows = (count + cols - 1) // cols
    a = math.radians(face)
    right = Vector((math.cos(a), math.sin(a), 0))
    fwd = Vector((-math.sin(a), math.cos(a), 0))
    for i in range(count):
        r, k = divmod(i, cols)
        p = c + right * ((k - (cols - 1) / 2) * spacing + rnd.uniform(-jitter, jitter)) - fwd * (r * spacing + rnd.uniform(-jitter, jitter))
        p.z = ground_z(p.x, p.y)
        inst = bpy.data.objects.new("GB_%s_%03d" % (name, i), None)
        inst.instance_type = "COLLECTION"
        inst.instance_collection = rnd.choice(variants)
        inst.location = p
        inst.rotation_euler.z = a + math.radians(rnd.uniform(-8, 8))
        out.objects.link(inst)
    return out

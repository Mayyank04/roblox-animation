"""Face textures drawn in code (numpy), Roblox style: simple black shapes on a transparent image.
Every expression becomes one image; heads switch expressions over time (see cast.py)."""
import bpy
import numpy as np

S = 512   # texture size
INK = (0.04, 0.035, 0.035)

# expression = eyes, brows, mouth (+ extras)
EXPRESSIONS = {
    "neutral":    ("dot", None, "flat"),
    "smile":      ("dot", None, "smile"),
    "happy":      ("happy", None, "grin"),
    "laugh":      ("happy", "raised", "laugh"),
    "grin":       ("dot", None, "grin"),
    "smirk":      ("dot", "one", "smirk"),
    "shock":      ("wide", "raised", "o"),
    "scared":     ("wide", "worried", "wobble"),
    "angry":      ("dot", "angry", "frown"),
    "furious":    ("dot", "angry", "shout"),
    "sad":        ("dot", "worried", "frown"),
    "cry":        ("closed", "worried", "wobble", "tears"),
    "determined": ("dot", "angry", "flat"),
    "sleep":      ("closed", None, "flat"),
    "wink":       ("wink", None, "grin"),
    "confused":   ("dot", "one", "wobble"),
    "evil":       ("dot", "angry", "evil"),
}


def _grid():
    y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    return x / S, 1.0 - y / S   # u right, v up


def _aa(d, w=1.5 / S):
    """signed distance (inside < 0) -> coverage 0..1 with antialiasing."""
    return np.clip(0.5 - d / w, 0, 1)


def _ellipse(u, v, cx, cy, rx, ry):
    return (np.sqrt(((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2) - 1.0) * min(rx, ry)


def _capsule(u, v, ax, ay, bx, by, r):
    pax, pay = u - ax, v - ay
    bax, bay = bx - ax, by - ay
    h = np.clip((pax * bax + pay * bay) / (bax * bax + bay * bay + 1e-9), 0, 1)
    return np.sqrt((pax - bax * h) ** 2 + (pay - bay * h) ** 2) - r


def _arc(u, v, cx, cy, r, a0, a1, th):
    """thick circular arc from angle a0..a1 (radians, 0 = right, ccw)."""
    ang = np.arctan2(v - cy, u - cx)
    d = np.abs(np.sqrt((u - cx) ** 2 + (v - cy) ** 2) - r) - th
    inside = (ang >= a0) & (ang <= a1)
    # caps
    e0 = np.sqrt((u - (cx + r * np.cos(a0))) ** 2 + (v - (cy + r * np.sin(a0))) ** 2) - th
    e1 = np.sqrt((u - (cx + r * np.cos(a1))) ** 2 + (v - (cy + r * np.sin(a1))) ** 2) - th
    return np.where(inside, d, np.minimum(e0, e1))


def draw(expr="smile", glasses=False, beard=None, blush=False, freckles=False, eye_color=None):
    """Return an RGBA float array (S, S, 4) for the expression."""
    spec = EXPRESSIONS.get(expr, EXPRESSIONS["smile"])
    eyes, brows, mouth = spec[:3]
    extra = spec[3] if len(spec) > 3 else None
    u, v = _grid()
    ink = np.zeros((S, S), np.float32)
    white = np.zeros((S, S), np.float32)
    teethw = np.zeros((S, S), np.float32)
    color_layers = []
    ex, ey = 0.36, 0.58        # left eye centre (mirrored for right)
    for side in (-1, 1):
        cx = 0.5 + side * (0.5 - ex)
        if eyes == "dot":
            ink = np.maximum(ink, _aa(_ellipse(u, v, cx, ey, 0.045, 0.07)))
        elif eyes == "wide":
            white = np.maximum(white, _aa(_ellipse(u, v, cx, ey, 0.085, 0.105)))
            ink = np.maximum(ink, _aa(np.abs(_ellipse(u, v, cx, ey, 0.085, 0.105)) - 0.012))
            ink = np.maximum(ink, _aa(_ellipse(u, v, cx, ey - 0.01, 0.028, 0.035)))
        elif eyes == "happy" or (eyes == "wink" and side == 1):
            ink = np.maximum(ink, _aa(_arc(u, v, cx, ey - 0.04, 0.06, 0.35, 2.8, 0.016)))
        elif eyes == "closed":
            ink = np.maximum(ink, _aa(_arc(u, v, cx, ey + 0.05, 0.06, -2.8, -0.35, 0.014)))
        else:  # wink left side
            ink = np.maximum(ink, _aa(_ellipse(u, v, cx, ey, 0.045, 0.07)))
        if brows == "angry":
            ink = np.maximum(ink, _aa(_capsule(u, v, cx - side * 0.06, ey + 0.1, cx + side * 0.06, ey + 0.16, 0.016)))
        elif brows == "worried":
            ink = np.maximum(ink, _aa(_capsule(u, v, cx - side * 0.06, ey + 0.16, cx + side * 0.06, ey + 0.1, 0.014)))
        elif brows == "raised":
            ink = np.maximum(ink, _aa(_arc(u, v, cx, ey + 0.08, 0.075, 0.6, 2.5, 0.013)))
        elif brows == "one" and side == 1:
            ink = np.maximum(ink, _aa(_capsule(u, v, cx - 0.06, ey + 0.15, cx + 0.06, ey + 0.17, 0.013)))
        if glasses:
            ink = np.maximum(ink, _aa(np.abs(_ellipse(u, v, cx, ey, 0.105, 0.11)) - 0.012))
        if extra == "tears":
            color_layers.append(((0.35, 0.65, 1.0), _aa(_ellipse(u, v, cx + side * 0.02, ey - 0.12, 0.022, 0.045))))
        if blush:
            color_layers.append(((1.0, 0.45, 0.45), 0.45 * _aa(_ellipse(u, v, cx + side * 0.04, ey - 0.14, 0.06, 0.03))))
    if glasses:
        ink = np.maximum(ink, _aa(_capsule(u, v, 0.43, ey + 0.01, 0.57, ey + 0.01, 0.01)))
    my = 0.34
    if mouth == "smile":
        ink = np.maximum(ink, _aa(_arc(u, v, 0.5, my + 0.08, 0.13, -2.6, -0.54, 0.016)))
    elif mouth == "flat":
        ink = np.maximum(ink, _aa(_capsule(u, v, 0.42, my, 0.58, my, 0.014)))
    elif mouth == "frown":
        ink = np.maximum(ink, _aa(_arc(u, v, 0.5, my - 0.1, 0.12, 0.6, 2.54, 0.016)))
    elif mouth == "smirk":
        ink = np.maximum(ink, _aa(_arc(u, v, 0.55, my + 0.06, 0.1, -2.2, -0.5, 0.015)))
    elif mouth in ("grin", "laugh", "shout", "evil"):
        h = {"grin": 0.07, "laugh": 0.11, "shout": 0.12, "evil": 0.06}[mouth]
        top = my + 0.03
        # D shape: flat top, round bottom
        d_mouth = np.maximum(_ellipse(u, v, 0.5, top, 0.15 if mouth != "shout" else 0.1, h), v - top)
        ink = np.maximum(ink, _aa(d_mouth))
        teeth = np.maximum(d_mouth, -(v - (top - 0.022)))
        teethw = np.maximum(teethw, _aa(teeth) * (1 if mouth != "shout" else 0))
        if mouth in ("laugh", "shout"):
            color_layers.append(((0.85, 0.25, 0.3), _aa(np.maximum(_ellipse(u, v, 0.5, top - h * 0.75, 0.07, 0.04), d_mouth))))
        if mouth == "evil":
            for k in (-0.08, 0.0, 0.08):
                teethw = np.minimum(teethw, 1 - _aa(_capsule(u, v, 0.5 + k, top - 0.03, 0.5 + k, top, 0.006)))
    elif mouth == "o":
        ink = np.maximum(ink, _aa(_ellipse(u, v, 0.5, my - 0.01, 0.05, 0.065)))
    elif mouth == "wobble":
        x = np.clip((u - 0.4) / 0.2, 0, 1)
        wy = my + 0.012 * np.sin(x * np.pi * 3)
        d = np.where((u > 0.4) & (u < 0.6), np.abs(v - wy) - 0.012, 1.0)
        ink = np.maximum(ink, _aa(d))
    if beard:
        bc = beard if isinstance(beard, (list, tuple)) else (0.22, 0.13, 0.07)
        cov = _aa(np.maximum(_ellipse(u, v, 0.5, 0.27, 0.27, 0.16), v - 0.36))
        cov = cov * (1 - _aa(_ellipse(u, v, 0.5, my, 0.1, 0.05)))
        color_layers.insert(0, (bc, cov * 0.95))
    if freckles:
        r = np.random.RandomState(3)
        for _ in range(10):
            fx, fy = r.uniform(0.3, 0.7), r.uniform(0.42, 0.5)
            color_layers.append(((0.55, 0.3, 0.2), _aa(_ellipse(u, v, fx, fy, 0.008, 0.008)) * 0.8))
    rgba = np.zeros((S, S, 4), np.float32)
    for c, a in color_layers:
        for i in range(3):
            rgba[..., i] = rgba[..., i] * (1 - a) + c[i] * a
        rgba[..., 3] = np.maximum(rgba[..., 3], a)
    for i in range(3):
        rgba[..., i] = rgba[..., i] * (1 - white) + 1.0 * white
    rgba[..., 3] = np.maximum(rgba[..., 3], white)
    for i in range(3):
        rgba[..., i] = rgba[..., i] * (1 - ink) + INK[i] * ink
    rgba[..., 3] = np.maximum(rgba[..., 3], ink)
    for i in range(3):
        rgba[..., i] = rgba[..., i] * (1 - teethw) + 1.0 * teethw
    return rgba


def image(expr="smile", **kw):
    """Get/create the Blender image for an expression (+ options)."""
    tag = "_".join(["%s%s" % (k[0], v if not isinstance(v, (list, tuple)) else "c") for k, v in sorted(kw.items()) if v])
    name = "GBFace_%s%s" % (expr, ("_" + tag) if tag else "")
    im = bpy.data.images.get(name)
    if im is not None:
        return im
    arr = draw(expr, **kw)
    im = bpy.data.images.new(name, S, S, alpha=True)
    im.pixels.foreach_set(np.flipud(arr).ravel())
    im.pack()
    try:
        im.colorspace_settings.name = "sRGB"
    except Exception:
        pass
    return im

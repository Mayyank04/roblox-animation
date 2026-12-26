"""Run a compiled story (build/story_compiled.json made by scripts/gb.py story) inside Blender.

    import gigabyte_kit as gb
    gb.story.run(r'''{ ...compiled json... }''')     # or gb.story.run("C:/gigabyte/myfilm/build/story_compiled.json")

Order: cast → place/acts per shot (in time order) → cameras + fx per shot → looks → frame range.
The world must be built BEFORE run() (world.py / gb.town / gb.cinema calls), because spots and
ground heights come from the world.
"""
import bpy, json, math, os
from .util import STATE, F, resolve
from . import cast, director, look

LAST = {}


def _load(src):
    if isinstance(src, dict):
        return src
    if isinstance(src, str) and src.strip().startswith("{"):
        return json.loads(src)
    with open(src, "r", encoding="utf-8") as f:
        return json.load(f)


def run(src, rebuild_cast=True):
    st = _load(src)
    LAST.clear()
    LAST.update(st)
    sc = bpy.context.scene
    fps = st.get("format", {}).get("fps", 30)
    if sc.render.fps != fps:
        sc.render.fps = fps
    from .util import restore
    restore()
    director.reset()
    # remove old cameras / cast from a previous run
    for o in list(bpy.data.objects):
        if o.name.startswith(("CAM_", "GB_aim_", "GB_fill_")):
            bpy.data.objects.remove(o, do_unlink=True)
    if rebuild_cast:
        for name in list((st.get("cast") or {}).keys()):
            c = bpy.data.collections.get("GB_Cast_" + name)
            if c:
                for o in list(c.all_objects):
                    bpy.data.objects.remove(o, do_unlink=True)
                bpy.data.collections.remove(c)
            STATE["actors"].pop(name, None)
    for name, opts in (st.get("cast") or {}).items():
        if name not in STATE["actors"]:
            o = dict(opts)
            o.pop("role", None)
            cast.Actor(name, **o)
    warn = []
    shots = st["shots"]
    # 1) acting, in time order
    for i, sh in enumerate(shots):
        t0 = sh["t0"]
        for name, pl in (sh.get("place") or {}).items():
            a = STATE["actors"].get(name)
            if a is None:
                warn.append("shot %d: unknown actor/mover '%s'" % (i + 1, name))
                continue
            if isinstance(pl, (str, list)):
                pl = {"spot": pl} if isinstance(pl, str) else {"pos": pl}
            if pl.get("hidden"):
                a.hide(t0) if hasattr(a, "hide") else None
                continue
            where = pl.get("spot") if "off" not in pl else {"spot": pl.get("spot"), "off": pl["off"]}
            if where is None:
                where = pl.get("pos")
            try:
                if isinstance(a, cast.Actor):
                    a.place(t0, where, face=pl.get("face"), h=pl.get("h", 0.0), base=pl.get("base"))
                else:
                    a.place(t0, where, face=pl.get("face"))
            except KeyError as e:
                warn.append("shot %d: %s" % (i + 1, e))
        for ac in sorted(sh.get("acts") or [], key=lambda x: x["t"]):
            a = STATE["actors"].get(ac.get("a"))
            if a is None:
                warn.append("shot %d: unknown actor '%s'" % (i + 1, ac.get("a")))
                continue
            d, t = ac["d"], ac["t"]
            dur = ac.get("dur")
            try:
                if d in ("walk", "run", "sneak", "march"):
                    a.walk(t, t + (dur or 2.0), ac["to"], style=d, face=ac.get("face"))
                elif d == "drive":
                    a.drive(t, t + (dur or 3.0), ac["to"], face=ac.get("face"))
                elif d == "turn":
                    a.turn(t, ac.get("to", "back"), dur or 0.4)
                elif d == "face":
                    a.face(t, ac.get("expr") or ac.get("name") or "smile")
                elif d == "look":
                    a.look(t, ac.get("yaw", 0), ac.get("pitch", 0), dur or 0.3)
                elif d in ("jump", "float", "land", "fall", "getup", "spin", "shake"):
                    fn = getattr(a, d)
                    kw = {k: v for k, v in ac.items() if k in ("h", "back", "turns", "amount")}
                    if dur:
                        kw["dur"] = dur
                    fn(t, **kw)
                elif d == "hide":
                    a.hide(t)
                elif d == "show":
                    a.show(t)
                elif d == "base":
                    a.base(t, ac.get("name", "idle"))
                else:  # named action: wave, point, cheer, clap, slam, throw, …
                    a.act(t, ac.get("name") or d, dur, hold=ac.get("hold", False))
            except Exception as e:
                warn.append("shot %d: %s %s failed: %s" % (i + 1, ac.get("a"), d, e))
    # 2) cameras (after acting, so they can follow moving subjects)
    for i, sh in enumerate(shots):
        cam = dict(sh.get("cam") or {})
        if "from" in cam:
            cam["side"] = cam.pop("from")
        if "on" not in cam and "pos" not in cam:
            cam["on"] = _first_actor(sh, st)
        try:
            director.shot(sh["t0"], sh["t1"], **cam)
        except Exception as e:
            warn.append("shot %d camera: %s" % (i + 1, e))
            director.shot(sh["t0"], sh["t1"], pos=[0, -30, 12], look=[0, 0, 1.5])
        for fx in sh.get("fx") or []:
            if "punch" in fx:
                director.punch(fx["t"], fx.get("punch", 0.15))
            if "shake" in fx:
                director.shake(fx["t"], fx.get("dur", 0.6), fx.get("shake", 0.08))
            try:
                _cinema_fx(i, fx)
            except Exception as e:
                warn.append("shot %d fx %s: %s" % (i + 1, list(fx.keys()), e))
    # 3) looks
    base = st.get("look", "golden")
    look.apply(base)
    cur = base
    for sh in shots:
        lk = sh.get("look") or base
        if lk != cur:
            look.key(sh["t0"], lk)
            cur = lk
        elif sh is shots[0]:
            look.key(0, lk)
    # 4) range
    sc.frame_start = 1
    sc.frame_end = int(math.ceil(F(st["total"])))
    sc.frame_set(1)
    msg = "[GB] STORY OK: %d shots, %.1f s, %d frames" % (len(shots), st["total"], sc.frame_end)
    print(msg)
    for w in warn:
        print("[GB] WARN", w)
    return {"ok": True, "shots": len(shots), "frames": sc.frame_end, "warnings": warn}


def _pt(target, lift=0.0):
    from mathutils import Vector
    p = resolve(target)
    return (p.x, p.y, p.z + lift)


def _cinema_fx(i, fx):
    """Premium effects (need gb.cinema): fireball, boom, steam, wave, wall, splash, rain."""
    try:
        from . import cinema as C
    except ImportError:
        return
    if C is None:
        return
    t = fx["t"]
    tag = "fx%02d_%d" % (i + 1, int(t * 100))
    if "fireball" in fx:
        f = fx["fireball"] if isinstance(fx["fireball"], dict) else {}
        C.fireball(tag, t, t + f.get("dur", 1.2), _pt(f["from"], f.get("lift", 3)), _pt(f["to"], 1), f.get("size", 4), explode=f.get("explode", True))
    if "boom" in fx:
        b = fx["boom"]
        C.boom(tag + "b", _pt(b if not isinstance(b, dict) else b["at"], 2), t, (b.get("size", 18) if isinstance(b, dict) else 18))
    if "steam" in fx:
        b = fx["steam"]
        C.steam(tag + "s", _pt(b if not isinstance(b, dict) else b["at"], 1), t, (b.get("size", 25) if isinstance(b, dict) else 25))
    if "splash" in fx:
        b = fx["splash"]
        C.splash_ring(tag + "r", _pt(b if not isinstance(b, dict) else b["at"], 0.05), t, color=(b.get("color", "#3a2414") if isinstance(b, dict) else "#3a2414"))
    if "wave" in fx:
        w = fx["wave"]
        C.wave(tag + "w", t, t + w.get("dur", 3), _pt(w["from"]), _pt(w["to"]), w.get("width", 120), w.get("height", 25))
    if "wall" in fx:
        w = fx["wall"]
        from . import mats
        m = {"mud": mats.mud(), "stone": mats.rock(), "ice": mats.glass("#bfe6ff"), "lava": mats.molten(10)}.get(w.get("kind", "mud"))
        C.rising_wall(tag + "m", _pt(w["a"]), _pt(w["b"]), t, t + w.get("dur", 1.5), w.get("height", 30), w.get("thick", 10), m)
    if "rain" in fx:
        w = fx["rain"] if isinstance(fx["rain"], dict) else {"at": fx["rain"]}
        C.rain(tag + "rain", _pt(w["at"]), w.get("area", 60), w.get("height", 30), w.get("amount", 6000))


def _first_actor(sh, st):
    if sh.get("place"):
        return list(sh["place"].keys())[0]
    for ac in sh.get("acts") or []:
        return ac.get("a")
    return list((st.get("cast") or {"street": 0}).keys())[0]


def proof_times():
    """One time per shot (40% into the shot): use with gb.render.proof()."""
    return [round(s["t0"] + (s["t1"] - s["t0"]) * 0.4, 2) for s in LAST.get("shots", [])]

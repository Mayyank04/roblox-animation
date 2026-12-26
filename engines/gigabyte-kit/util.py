"""Small helpers used by every GigaByte module. Units: metres, seconds, degrees."""
import bpy, math, random
from mathutils import Vector, Euler

STATE = {"fps": 30, "seed": 7, "spots": {}, "actors": {}, "movers": {}}


def fps():
    return bpy.context.scene.render.fps / bpy.context.scene.render.fps_base


def F(t):
    """seconds -> frame number (frame 1 = t 0)."""
    return 1 + t * fps()


def rng(seed=None):
    return random.Random(STATE["seed"] if seed is None else seed)


def hexrgb(h, a=1.0):
    """'#ff8800' -> linear RGBA (Blender colour pickers are linear)."""
    if isinstance(h, (list, tuple)):
        c = list(h) + [a] * (4 - len(h))
        return tuple(c[:4])
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (lin(r), lin(g), lin(b), a)


def col(name, parent=None):
    """Get or create a collection (linked to the scene, or under `parent`)."""
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c


def link(obj, collection="GB_World"):
    c = col(collection) if isinstance(collection, str) else collection
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    c.objects.link(obj)
    return obj


def empty(name, loc=(0, 0, 0), collection="GB_Rig", size=0.2, kind="PLAIN_AXES"):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = kind
    e.empty_display_size = size
    e.location = loc
    link(e, collection)
    return e


def mesh_obj(name, verts, faces, collection="GB_World", mat=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    me.update()
    ob = bpy.data.objects.new(name, me)
    link(ob, collection)
    if mat is not None:
        me.materials.append(mat)
    return ob


def box(name, size=(1, 1, 1), loc=(0, 0, 0), mat=None, collection="GB_World", bevel=0.0, rot=(0, 0, 0), origin="center"):
    """Axis-aligned box. origin='bottom' puts the origin at the bottom face centre."""
    sx, sy, sz = (v / 2 for v in size)
    z0, z1 = (-sz, sz) if origin == "center" else (0, 2 * sz)
    v = [(-sx, -sy, z0), (sx, -sy, z0), (sx, sy, z0), (-sx, sy, z0),
         (-sx, -sy, z1), (sx, -sy, z1), (sx, sy, z1), (-sx, sy, z1)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    ob = mesh_obj(name, v, f, collection, mat)
    ob.location = loc
    ob.rotation_euler = [math.radians(a) for a in rot]
    if bevel > 0:
        bv = ob.modifiers.new("bevel", "BEVEL")
        bv.width = bevel
        bv.segments = 3
        bv.limit_method = "NONE"
        smooth(ob)
    return ob


def cylinder(name, r=0.5, h=1.0, n=24, loc=(0, 0, 0), mat=None, collection="GB_World", r2=None, cap=True, bevel=0.0, origin="bottom"):
    """Vertical cylinder (or cone/frustum with r2). Origin at the bottom unless origin='center'."""
    r2 = r if r2 is None else r2
    z0 = 0 if origin == "bottom" else -h / 2
    v, f = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        v.append((r * math.cos(a), r * math.sin(a), z0))
    for i in range(n):
        a = 2 * math.pi * i / n
        v.append((r2 * math.cos(a), r2 * math.sin(a), z0 + h))
    for i in range(n):
        j = (i + 1) % n
        f.append((i, j, n + j, n + i))
    if cap:
        f.append(tuple(reversed(range(n))))
        if r2 > 1e-4:
            f.append(tuple(range(n, 2 * n)))
    ob = mesh_obj(name, v, f, collection, mat)
    ob.location = loc
    if bevel > 0:
        bv = ob.modifiers.new("bevel", "BEVEL")
        bv.width = bevel
        bv.segments = 3
        bv.limit_method = "ANGLE"
    smooth(ob, angle=40)
    return ob


def sphere(name, r=0.5, loc=(0, 0, 0), mat=None, collection="GB_World", seg=24, rings=12, scale=(1, 1, 1)):
    v, f = [], []
    for j in range(rings + 1):
        th = math.pi * j / rings
        for i in range(seg):
            ph = 2 * math.pi * i / seg
            v.append((r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r * math.cos(th)))
    for j in range(rings):
        for i in range(seg):
            a = j * seg + i
            b = j * seg + (i + 1) % seg
            f.append((a, b, b + seg, a + seg))
    ob = mesh_obj(name, v, f, collection, mat)
    me = ob.data
    bpy.context.view_layer.update()
    # weld poles
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)   # outward normals (volumes need them)
    bm.to_mesh(me)
    bm.free()
    ob.location = loc
    ob.scale = scale
    smooth(ob, angle=180)
    return ob


def plane(name, size=(10, 10), loc=(0, 0, 0), mat=None, collection="GB_World", subdiv=0):
    sx, sy = size[0] / 2, size[1] / 2
    if subdiv <= 0:
        ob = mesh_obj(name, [(-sx, -sy, 0), (sx, -sy, 0), (sx, sy, 0), (-sx, sy, 0)], [(0, 1, 2, 3)], collection, mat)
    else:
        n = subdiv
        v = [(-sx + 2 * sx * i / n, -sy + 2 * sy * j / n, 0) for j in range(n + 1) for i in range(n + 1)]
        f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
        ob = mesh_obj(name, v, f, collection, mat)
    ob.location = loc
    uv_project(ob, scale=1.0)
    return ob


def uv_project(ob, scale=1.0):
    """Simple planar/box UVs in world-ish units so tiled textures look right."""
    me = ob.data
    if not me.uv_layers:
        me.uv_layers.new(name="UV")
    uv = me.uv_layers.active.data
    for poly in me.polygons:
        n = poly.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            if ax == 2:
                uv[li].uv = (co.x * scale, co.y * scale)
            elif ax == 1:
                uv[li].uv = (co.x * scale, co.z * scale)
            else:
                uv[li].uv = (co.y * scale, co.z * scale)


def smooth(ob, angle=35):
    """Smooth shading with sharp edges above `angle` degrees (Blender 4.1+ API)."""
    me = ob.data
    try:
        me.shade_smooth()
        if angle < 180:
            me.set_sharp_from_angle(angle=math.radians(angle))
    except Exception:
        for p in me.polygons:
            p.use_smooth = True


def look_at_rot(src, dst):
    d = Vector(dst) - Vector(src)
    return d.to_track_quat("-Z", "Y").to_euler()


def key(obj, path, t, value=None, index=-1, interp=None):
    """Keyframe obj.<path> at time t (seconds). Optionally set value first."""
    if value is not None:
        _setattr_path(obj, path, value)
    obj.keyframe_insert(data_path=path, frame=F(t), index=index)
    if interp:
        set_interp(obj, path, F(t), interp)


def _setattr_path(obj, path, value):
    if path.startswith('["'):
        obj[path[2:-2]] = value
        return
    parts = path.split(".")
    o = obj
    for p in parts[:-1]:
        o = getattr(o, p)
    setattr(o, parts[-1], value)


def fcurves_of(id_data):
    """All F-curves of an ID (works with Blender 4.4+ layered actions and older ones)."""
    ad = id_data.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves") and len(getattr(act, "fcurves", [])):
        return list(act.fcurves)
    out = []
    try:
        for layer in act.layers:
            for strip in layer.strips:
                slot = ad.action_slot
                cb = strip.channelbag(slot) if slot else None
                if cb:
                    out.extend(cb.fcurves)
    except Exception:
        pass
    return out


def set_interp(obj, path, frame, interp):
    for fc in fcurves_of(obj):
        if fc.data_path == path:
            for kp in fc.keyframe_points:
                if abs(kp.co.x - frame) < 0.01:
                    kp.interpolation = interp


def all_interp(obj, interp="BEZIER", easing=None, path=None):
    for fc in fcurves_of(obj):
        if path and fc.data_path != path:
            continue
        for kp in fc.keyframe_points:
            kp.interpolation = interp
            if easing:
                kp.easing = easing


def ground_z(x, y):
    """Height of the ground under (x, y): ray-cast down against objects tagged as ground."""
    dg = bpy.context.evaluated_depsgraph_get()
    hit, loc, n, idx, ob, mx = bpy.context.scene.ray_cast(dg, Vector((x, y, 500)), Vector((0, 0, -1)))
    if hit and ob is not None and ob.get("gb_ground"):
        return loc.z
    best = 0.0
    if hit:
        # walk down through non-ground hits
        z = loc.z - 0.01
        for _ in range(8):
            hit, loc, n, idx, ob, mx = bpy.context.scene.ray_cast(dg, Vector((x, y, z)), Vector((0, 0, -1)))
            if not hit:
                break
            if ob.get("gb_ground"):
                return loc.z
            z = loc.z - 0.01
    return best


def spot(name, pos=None, face=0.0):
    """Register or read a named spot: gb.util.spot('h1_door', (x,y,z), face_deg)."""
    if pos is not None:
        STATE["spots"][name] = (tuple(pos), float(face))
        e = empty("SPOT_" + name, pos, "GB_Spots", 0.4, "SINGLE_ARROW")
        e.rotation_euler = (math.radians(-90), 0, math.radians(face))
        e.hide_render = True
    if name not in STATE["spots"]:
        restore()
    return STATE["spots"].get(name)


def restore():
    """Rebuild the kit's memory from the saved .blend (after Blender was restarted): spots + terrain."""
    for ob in bpy.data.objects:
        if ob.name.startswith("SPOT_") and ob.name[5:] not in STATE["spots"]:
            STATE["spots"][ob.name[5:]] = (tuple(ob.location), math.degrees(ob.rotation_euler.z))
    t = bpy.data.objects.get("GB_Terrain")
    if t is not None and "terrain" not in STATE and t.get("gb_terrain"):
        import json
        from . import cinema
        d = json.loads(t["gb_terrain"])
        STATE["terrain"] = cinema.Terrain(t, d["size"], d["height"], d["seed"], d["valley"], d["valley_w"], d["flat"], d["river_level"])


def resolve(target):
    """Spot name / actor name / object name / [x,y,z] / {spot, off} -> Vector (world)."""
    if target is None:
        return None
    if isinstance(target, (list, tuple)):
        if len(target) == 2:
            return Vector((target[0], target[1], ground_z(target[0], target[1])))
        return Vector(target)
    if isinstance(target, dict):
        base = resolve(target.get("spot") or target.get("pos"))
        face = STATE["spots"].get(target.get("spot"), ((0, 0, 0), 0.0))[1]
        off = target.get("off", [0, 0])
        a = math.radians(face)
        right = Vector((math.cos(a), math.sin(a), 0))
        fwd = Vector((-math.sin(a), math.cos(a), 0))
        p = base + right * off[0] + fwd * off[1]
        p.z = ground_z(p.x, p.y) if len(off) < 3 else base.z + off[2]
        return p
    if target not in STATE["spots"] and bpy.data.objects.get("SPOT_" + str(target)):
        restore()
    if target in STATE["spots"]:
        return Vector(STATE["spots"][target][0])
    if target in STATE["actors"]:
        return STATE["actors"][target].root.matrix_world.translation.copy()
    ob = bpy.data.objects.get(target)
    if ob:
        return ob.matrix_world.translation.copy()
    raise KeyError("GigaByte: unknown place '%s'" % target)


def clear_scene(keep_kit=True):
    """Delete everything GigaByte made (objects, collections) for a clean rebuild."""
    for c in list(bpy.data.collections):
        if c.name.startswith("GB_"):
            for o in list(c.all_objects):
                bpy.data.objects.remove(o, do_unlink=True)
            bpy.data.collections.remove(c)
    for o in list(bpy.data.objects):
        if o.name.startswith(("GB", "SPOT_", "CAM_")):
            bpy.data.objects.remove(o, do_unlink=True)
    STATE["spots"].clear()
    STATE["actors"].clear()
    STATE["movers"].clear()
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.cameras, bpy.data.lights, bpy.data.curves):
        for d in list(block):
            if d.users == 0:
                block.remove(d)

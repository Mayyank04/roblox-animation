"""Materials. Every function returns a cached bpy material. All procedural (no image files needed),
so they work offline in any Blender 4.2+ / 5.x. Colours are hex strings."""
import bpy
from .util import hexrgb

_CACHE = {}


def _new(name):
    m = bpy.data.materials.get(name)
    if m is not None:
        return m, None
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    _CACHE[name] = m
    return m, nt


def _out(nt, shader_socket, disp=None):
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    o.location = (600, 0)
    nt.links.new(shader_socket, o.inputs["Surface"])
    if disp is not None:
        nt.links.new(disp, o.inputs["Displacement"])
    return o


def _bsdf(nt, color="#cccccc", rough=0.5, metal=0.0, spec=0.5, coat=0.0):
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = hexrgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs:
            b.inputs[k].default_value = spec
            break
    if coat and "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
    return b


def _set_vp(m, color):
    try:
        m.diffuse_color = hexrgb(color)
    except Exception:
        pass


def plain(color="#cccccc", rough=0.55, metal=0.0, name=None, coat=0.0):
    name = name or "GB_%s_%.2f_%.1f" % (color, rough, metal)
    m, nt = _new(name)
    if nt is None:
        return m
    b = _bsdf(nt, color, rough, metal, coat=coat)
    _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def plastic(color):
    """Roblox-style smooth plastic: soft sheen, slight coat."""
    return plain(color, rough=0.5, name="GB_plastic_" + color, coat=0.0)


def emissive(color="#ffd27a", strength=8.0, name=None):
    name = name or "GB_emit_%s_%.1f" % (color, strength)
    m, nt = _new(name)
    if nt is None:
        return m
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = hexrgb(color)
    e.inputs["Strength"].default_value = strength
    _out(nt, e.outputs[0])
    _set_vp(m, color)
    return m


def _noise_mix(nt, c1, c2, scale=4.0, detail=6.0, rough_tex=0.5, coord="Object", lo=0.35, hi=0.7, kind="noise"):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    if kind == "voronoi":
        tx = nt.nodes.new("ShaderNodeTexVoronoi")
        tx.inputs["Scale"].default_value = scale
        out = tx.outputs["Distance"]
    else:
        tx = nt.nodes.new("ShaderNodeTexNoise")
        tx.inputs["Scale"].default_value = scale
        tx.inputs["Detail"].default_value = detail
        tx.inputs["Roughness"].default_value = rough_tex
        out = tx.outputs["Fac"]
    nt.links.new(tc.outputs[coord], tx.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = lo
    ramp.color_ramp.elements[0].color = hexrgb(c1)
    ramp.color_ramp.elements[1].position = hi
    ramp.color_ramp.elements[1].color = hexrgb(c2)
    nt.links.new(out, ramp.inputs["Fac"])
    return tx, ramp


def _bump(nt, height_socket, strength=0.3, dist=0.1):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    if "Distance" in bp.inputs:
        bp.inputs["Distance"].default_value = dist
    nt.links.new(height_socket, bp.inputs["Height"])
    return bp


def textured(name, c1, c2, scale=3.0, rough=0.7, bump=0.25, detail=8.0, lo=0.3, hi=0.75, kind="noise", metal=0.0):
    """Generic two-colour noisy surface (dirt, grass, plaster, stone…)."""
    m, nt = _new("GB_" + name)
    if nt is None:
        return m
    tx, ramp = _noise_mix(nt, c1, c2, scale, detail, lo=lo, hi=hi, kind=kind)
    b = _bsdf(nt, c1, rough, metal)
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    if bump:
        n2 = nt.nodes.new("ShaderNodeTexNoise")
        n2.inputs["Scale"].default_value = scale * 6
        n2.inputs["Detail"].default_value = 10
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
        bp = _bump(nt, n2.outputs["Fac"], bump)
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, c1)
    return m


# ---------------------------------------------------------------- named surfaces
def grass():
    return textured("grass", "#4d7d2a", "#8fb84a", scale=0.8, rough=0.85, bump=0.3)


def dry_grass():
    return textured("drygrass", "#8a7a3a", "#c9b46a", scale=2.0, rough=0.9, bump=0.35)


def dirt():
    return textured("dirt", "#5a4330", "#8a6a4a", scale=2.0, rough=0.9, bump=0.4)


def sand():
    return textured("sand", "#c9b083", "#e6d3a8", scale=3.0, rough=0.9, bump=0.15)


def asphalt():
    return textured("asphalt", "#2a2b2f", "#43454b", scale=12.0, rough=0.8, bump=0.25)


def sidewalk():
    return textured("sidewalk", "#9c9a94", "#bdbab2", scale=6.0, rough=0.8, bump=0.12)


def concrete():
    return textured("concrete", "#8d8a84", "#b3afa7", scale=4.0, rough=0.85, bump=0.15)


def rock():
    return textured("rock", "#4a4642", "#7d766d", scale=1.5, rough=0.85, bump=0.6, detail=12)


def dark_rock():
    return textured("darkrock", "#1d1a19", "#3d3532", scale=1.2, rough=0.8, bump=0.7, detail=12)


def wood(color="#7a5233"):
    m, nt = _new("GB_wood_" + color)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0, 12.0, 1.0)
    w = nt.nodes.new("ShaderNodeTexWave")
    w.inputs["Scale"].default_value = 2.0
    w.inputs["Distortion"].default_value = 6.0
    w.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], w.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    base = hexrgb(color)
    ramp.color_ramp.elements[0].color = tuple(c * 0.55 for c in base[:3]) + (1,)
    ramp.color_ramp.elements[1].color = base
    nt.links.new(w.outputs["Fac"], ramp.inputs["Fac"])
    b = _bsdf(nt, color, 0.6)
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    bp = _bump(nt, w.outputs["Fac"], 0.15)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def brick(color="#8e3b2e", mortar="#bdb5a6", scale=4.0):
    m, nt = _new("GB_brick_" + color)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Color1"].default_value = hexrgb(color)
    c2 = hexrgb(color)
    br.inputs["Color2"].default_value = (c2[0] * 0.75, c2[1] * 0.75, c2[2] * 0.75, 1)
    br.inputs["Mortar"].default_value = hexrgb(mortar)
    br.inputs["Scale"].default_value = scale
    br.inputs["Mortar Size"].default_value = 0.02
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    b = _bsdf(nt, color, 0.85)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    bp = _bump(nt, br.outputs["Fac"], 0.3)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def cobble(c1="#4d4c4a", c2="#8b8883"):
    """Cobblestone street: voronoi stones with dark gaps and bump."""
    m, nt = _new("GB_cobble")
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    v = nt.nodes.new("ShaderNodeTexVoronoi")
    v.feature = "DISTANCE_TO_EDGE"
    v.inputs["Scale"].default_value = 3.0
    nt.links.new(tc.outputs["Object"], v.inputs["Vector"])
    v2 = nt.nodes.new("ShaderNodeTexVoronoi")
    v2.inputs["Scale"].default_value = 3.0
    nt.links.new(tc.outputs["Object"], v2.inputs["Vector"])
    edge = nt.nodes.new("ShaderNodeValToRGB")
    edge.color_ramp.elements[0].position = 0.0
    edge.color_ramp.elements[0].color = (0, 0, 0, 1)
    edge.color_ramp.elements[1].position = 0.08
    edge.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(v.outputs["Distance"], edge.inputs["Fac"])
    stone = nt.nodes.new("ShaderNodeValToRGB")
    stone.color_ramp.elements[0].color = hexrgb(c1)
    stone.color_ramp.elements[1].color = hexrgb(c2)
    nt.links.new(v2.outputs["Color"], stone.inputs["Fac"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    nt.links.new(stone.outputs["Color"], mix.inputs[6])
    nt.links.new(edge.outputs["Color"], mix.inputs[7])
    b = _bsdf(nt, c1, 0.6)
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    bp = _bump(nt, edge.outputs["Color"], 0.6)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, c2)
    return m


def roof_tiles(color="#9b3324"):
    m, nt = _new("GB_roof_" + color)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    c = hexrgb(color)
    br.inputs["Color1"].default_value = c
    br.inputs["Color2"].default_value = (c[0] * 0.8, c[1] * 0.8, c[2] * 0.8, 1)
    br.inputs["Mortar"].default_value = (c[0] * 0.4, c[1] * 0.4, c[2] * 0.4, 1)
    br.inputs["Scale"].default_value = 3.0
    br.inputs["Mortar Size"].default_value = 0.015
    br.inputs["Brick Width"].default_value = 0.35
    br.inputs["Row Height"].default_value = 0.2
    nt.links.new(tc.outputs["UV"], br.inputs["Vector"])
    b = _bsdf(nt, color, 0.55)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    bp = _bump(nt, br.outputs["Fac"], 0.4)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def glass(color="#9fc6d8", night_glow=0.0):
    name = "GB_glass_%s_%.1f" % (color, night_glow)
    m, nt = _new(name)
    if nt is None:
        return m
    b = _bsdf(nt, color, 0.05, 0.0)
    if night_glow > 0:
        e = nt.nodes.new("ShaderNodeEmission")
        e.inputs["Color"].default_value = hexrgb("#ffc77a")
        e.inputs["Strength"].default_value = night_glow
        add = nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(b.outputs[0], add.inputs[0])
        nt.links.new(e.outputs[0], add.inputs[1])
        _out(nt, add.outputs[0])
    else:
        _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def water(color="#1f6f8b", deep="#0a2f40", rough=0.03, waves=0.35, wave_scale=1.2, clear=False):
    """Water surface: glossy, tinted, animated ripples (animate via 4D noise W)."""
    name = "GB_water_%s" % color
    m, nt = _new(name)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.noise_dimensions = "4D"
    n.inputs["Scale"].default_value = wave_scale
    n.inputs["Detail"].default_value = 6.0
    n.name = "GB_WAVES"
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    try:
        n.inputs["W"].driver_add("default_value").driver.expression = "frame/60"
    except Exception:
        pass
    b = _bsdf(nt, color, rough, 0.0, spec=0.6)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = hexrgb(deep)
    mix.inputs[7].default_value = hexrgb(color)
    nt.links.new(lw.outputs["Facing"], mix.inputs["Factor"])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    if clear and "Transmission Weight" in b.inputs:
        b.inputs["Transmission Weight"].default_value = 0.6
    bp = _bump(nt, n.outputs["Fac"], waves, 0.2)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, color)
    return m


def mud():
    """Wet brown mud: glossy puddles + rough dry patches."""
    m, nt = _new("GB_mud")
    if nt is None:
        return m
    tx, ramp = _noise_mix(nt, "#2b1a10", "#5a3a22", scale=1.5, detail=8)
    b = _bsdf(nt, "#3a2414", 0.15)
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    rr = nt.nodes.new("ShaderNodeValToRGB")
    rr.color_ramp.elements[0].position = 0.45
    rr.color_ramp.elements[0].color = (0.05, 0.05, 0.05, 1)
    rr.color_ramp.elements[1].position = 0.6
    rr.color_ramp.elements[1].color = (0.7, 0.7, 0.7, 1)
    nt.links.new(tx.outputs["Fac"], rr.inputs["Fac"])
    nt.links.new(rr.outputs["Color"], b.inputs["Roughness"])
    bp = _bump(nt, tx.outputs["Fac"], 0.5, 0.3)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, "#3a2414")
    return m


def lava(glow=18.0, crust="#140d0b"):
    """Cooling lava: black crust with glowing orange cracks (voronoi edges)."""
    m, nt = _new("GB_lava_%.0f" % glow)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    v = nt.nodes.new("ShaderNodeTexVoronoi")
    v.feature = "DISTANCE_TO_EDGE"
    v.inputs["Scale"].default_value = 1.4
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 2.0
    nz.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    add = nt.nodes.new("ShaderNodeVectorMath")
    add.operation = "ADD"
    sc = nt.nodes.new("ShaderNodeVectorMath")
    sc.operation = "SCALE"
    sc.inputs["Scale"].default_value = 0.4
    nt.links.new(nz.outputs["Color"], sc.inputs[0])
    nt.links.new(tc.outputs["Object"], add.inputs[0])
    nt.links.new(sc.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], v.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.0
    cr.color_ramp.elements[0].color = (1, 1, 1, 1)
    cr.color_ramp.elements[1].position = 0.06
    cr.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(v.outputs["Distance"], cr.inputs["Fac"])
    hot = nt.nodes.new("ShaderNodeValToRGB")
    hot.color_ramp.elements[0].color = hexrgb("#ff3a05")
    hot.color_ramp.elements[1].color = hexrgb("#ffb21a")
    nt.links.new(nz.outputs["Fac"], hot.inputs["Fac"])
    b = _bsdf(nt, crust, 0.55)
    b.inputs["Base Color"].default_value = hexrgb(crust)
    nt.links.new(hot.outputs["Color"], b.inputs["Emission Color"] if "Emission Color" in b.inputs else b.inputs["Emission"])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = glow
    nt.links.new(cr.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs[0], b.inputs["Emission Strength"])
    bp = _bump(nt, cr.outputs["Color"], -0.6, 0.2)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, "#3a120a")
    return m


def molten(glow=12.0):
    """Fully molten, flowing lava (rivers): bright, animated stretch noise."""
    m, nt = _new("GB_molten")
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.4, 2.0, 1.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = 3.0
    nz.inputs["Detail"].default_value = 8.0
    try:
        nz.inputs["W"].driver_add("default_value").driver.expression = "frame/90"
    except Exception:
        pass
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.35, hexrgb("#1a0805")
    els[1].position, els[1].color = 0.62, hexrgb("#ffb020")
    e3 = els.new(0.5)
    e3.color = hexrgb("#ff3d00")
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Strength"].default_value = glow
    nt.links.new(ramp.outputs["Color"], e.inputs["Color"])
    _out(nt, e.outputs[0])
    _set_vp(m, "#ff5a10")
    return m


def snowrock(snow_from=0.62):
    """Mountain surface: rock on slopes, snow on flat high parts (uses Generated Z + normal)."""
    m, nt = _new("GB_snowrock_%.2f" % snow_from)
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 6.0
    nz.inputs["Detail"].default_value = 10.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    addh = nt.nodes.new("ShaderNodeMath")
    addh.operation = "MULTIPLY_ADD"
    addh.inputs[1].default_value = 0.15
    nt.links.new(nz.outputs["Fac"], addh.inputs[0])
    nt.links.new(sep.outputs["Z"], addh.inputs[2])
    hr = nt.nodes.new("ShaderNodeMapRange")
    hr.inputs["From Min"].default_value = snow_from
    hr.inputs["From Max"].default_value = snow_from + 0.08
    nt.links.new(addh.outputs[0], hr.inputs["Value"])
    rock_tx, rock_ramp = _noise_mix(nt, "#3e3a37", "#6f6862", scale=2.0, detail=12)
    snow = nt.nodes.new("ShaderNodeRGB")
    snow.outputs[0].default_value = hexrgb("#eef2f6")
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(hr.outputs["Result"], mix.inputs["Factor"])
    nt.links.new(rock_ramp.outputs["Color"], mix.inputs[6])
    nt.links.new(snow.outputs[0], mix.inputs[7])
    b = _bsdf(nt, "#5a5550", 0.8)
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 18.0
    n2.inputs["Detail"].default_value = 12.0
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    bp = _bump(nt, n2.outputs["Fac"], 0.55)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, "#6f6862")
    return m


def terrain_mat(low="#4f6b2c", mid="#8d8045", high="#6d655d", top="#eef2f6", snow=0.8):
    """Height-blended landscape: grass (low) → dry grass → rock → snow (by Generated Z + slope)."""
    m, nt = _new("GB_terrain_%s_%s" % (low, high))
    if nt is None:
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 8.0
    nz.inputs["Detail"].default_value = 10.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    h = nt.nodes.new("ShaderNodeMath")
    h.operation = "MULTIPLY_ADD"
    h.inputs[1].default_value = 0.12
    nt.links.new(nz.outputs["Fac"], h.inputs[0])
    nt.links.new(sep.outputs["Z"], h.inputs[2])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.05, hexrgb(low)
    els[1].position, els[1].color = snow, hexrgb(top)
    e = els.new(0.35)
    e.color = hexrgb(mid)
    e = els.new(0.55)
    e.color = hexrgb(high)
    e = els.new(snow - 0.05)
    e.color = hexrgb(high)
    nt.links.new(h.outputs[0], ramp.inputs["Fac"])
    # slope: steep faces become rock
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sepn = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Normal"], sepn.inputs[0])
    sl = nt.nodes.new("ShaderNodeMapRange")
    sl.inputs["From Min"].default_value = 0.82
    sl.inputs["From Max"].default_value = 0.6
    nt.links.new(sepn.outputs["Z"], sl.inputs["Value"])
    rock_tx, rock_ramp = _noise_mix(nt, "#3b3733", "#6a625a", scale=3.0, detail=12)
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(sl.outputs["Result"], mix.inputs["Factor"])
    nt.links.new(ramp.outputs["Color"], mix.inputs[6])
    nt.links.new(rock_ramp.outputs["Color"], mix.inputs[7])
    # natural patches: big (25 m) + small (3 m) light/dark variation so flat fields never look like one flat colour
    pa = nt.nodes.new("ShaderNodeTexNoise")
    pa.inputs["Scale"].default_value = 0.04
    pa.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], pa.inputs["Vector"])
    pb = nt.nodes.new("ShaderNodeTexNoise")
    pb.inputs["Scale"].default_value = 0.35
    pb.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], pb.inputs["Vector"])
    pm = nt.nodes.new("ShaderNodeMath")
    pm.operation = "MULTIPLY_ADD"
    pm.inputs[1].default_value = 0.5
    nt.links.new(pb.outputs["Fac"], pm.inputs[0])
    nt.links.new(pa.outputs["Fac"], pm.inputs[2])
    pr = nt.nodes.new("ShaderNodeValToRGB")
    pr.color_ramp.elements[0].position, pr.color_ramp.elements[0].color = 0.45, hexrgb("#8a9a6a")
    pr.color_ramp.elements[1].position, pr.color_ramp.elements[1].color = 0.85, hexrgb("#ffffe6")
    nt.links.new(pm.outputs[0], pr.inputs["Fac"])
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type = "RGBA"
    mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0
    nt.links.new(mix.outputs[2], mul.inputs[6])
    nt.links.new(pr.outputs["Color"], mul.inputs[7])
    b = _bsdf(nt, low, 0.85)
    nt.links.new(mul.outputs[2], b.inputs["Base Color"])
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 40.0
    n2.inputs["Detail"].default_value = 8.0
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    bp = _bump(nt, n2.outputs["Fac"], 0.35)
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _out(nt, b.outputs[0])
    _set_vp(m, low)
    return m


def volume(color="#888888", density=0.05, anisotropy=0.3, name=None, emit=None, emit_strength=0.0, noise=0.0):
    """Volume material for mist, smoke, steam, clouds. noise>0 adds a cloudy density texture."""
    name = name or "GB_vol3_%s_%.3f_%.1f_%s_%.2f" % (color, density, noise, emit, emit_strength)
    m, nt = _new(name)
    if nt is None:
        return m
    pv = nt.nodes.new("ShaderNodeVolumePrincipled")
    pv.inputs["Color"].default_value = hexrgb(color)
    pv.inputs["Density"].default_value = density
    pv.inputs["Anisotropy"].default_value = anisotropy
    if emit:
        pv.inputs["Emission Color"].default_value = hexrgb(emit)
        pv.inputs["Emission Strength"].default_value = emit_strength
    if noise > 0:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = noise
        nz.inputs["Detail"].default_value = 6
        # Object coords: volume meshes are made UNIT size (radius 1) and sized with object scale,
        # so a 3 m puff and a 300 m plume get the same soft round shape (see cinema._puff)
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        gr = nt.nodes.new("ShaderNodeTexGradient")
        gr.gradient_type = "SPHERICAL"
        nt.links.new(tc.outputs["Object"], gr.inputs["Vector"])
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(nz.outputs["Fac"], mul.inputs[0])
        nt.links.new(gr.outputs["Fac"], mul.inputs[1])
        cr = nt.nodes.new("ShaderNodeMapRange")
        cr.inputs["From Min"].default_value = 0.12
        cr.inputs["From Max"].default_value = 0.45
        cr.inputs["To Max"].default_value = density
        nt.links.new(mul.outputs[0], cr.inputs["Value"])
        nt.links.new(cr.outputs["Result"], pv.inputs["Density"])
        if emit:  # glow only where the smoke/fire actually is (soft edges, no glowing ball)
            em = nt.nodes.new("ShaderNodeMath")
            em.operation = "MULTIPLY"
            em.inputs[1].default_value = emit_strength / max(density, 1e-4)
            nt.links.new(cr.outputs["Result"], em.inputs[0])
            nt.links.new(em.outputs[0], pv.inputs["Emission Strength"])
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(pv.outputs[0], o.inputs["Volume"])
    _set_vp(m, color)
    return m


def flag(c1="#c0392b", c2="#f1c40f"):
    m, nt = _new("GB_flag_%s_%s" % (c1, c2))
    if nt is None:
        return m
    b = _bsdf(nt, c1, 0.7)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    st = nt.nodes.new("ShaderNodeMath")
    st.operation = "GREATER_THAN"
    st.inputs[1].default_value = 0.8
    nt.links.new(sep.outputs["Z"], st.inputs[0])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = hexrgb(c1)
    mix.inputs[7].default_value = hexrgb(c2)
    nt.links.new(st.outputs[0], mix.inputs["Factor"])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    try:
        m.use_backface_culling = False
    except Exception:
        pass
    _out(nt, b.outputs[0])
    _set_vp(m, c1)
    return m

"""Photoreal renders of the mini bass in Blender, built from geometry/mini_geometry.json.

Usage (headless):
  blender -b --factory-startup --python-exit-code 1 -P tools/render_bass.py -- \
      geometry/mini_geometry.json docs/renders flatlay,hero,headstock [samples]
  ... -- geometry/mini_geometry.json docs/renders turntable:72 48

Drawing coordinates are mm with x from the tail and y negative on the bass side.
Blender uses metres with +Y on the bass side, so the bass side is at the top of
a top-down view, as in Ibanez's product photo.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
GEO_PATH, OUT_DIR, SHOTS = argv[0], argv[1], argv[2].split(",")
SAMPLES = int(argv[3]) if len(argv) > 3 else 128
os.makedirs(OUT_DIR, exist_ok=True)

G = json.load(open(GEO_PATH))
MM = 0.001
NUT, SADDLE, NK = G["nut_x"], G["saddle_x"], G["neck"]
NUT_Y, BR_Y, WIDTH = [-15, -5, 5, 15], [-24, -8, 8, 24], [2.4, 2.0, 1.7, 1.4]
HEAD_END = max(p[0] for p in G["head"])
CX = (2 + HEAD_END) / 2 * MM


def hw(x):
    return NK["nut_half"] + (NUT - x) / (NUT - NK["heel_x"]) * (NK["heel_half"] - NK["nut_half"])


def V(x, y, z):
    return Vector((x * MM, -y * MM, z * MM))


def fret_x(n):
    return G["fret_x"][n]


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
PARTS = []


def keep(ob):
    PARTS.append(ob)
    return ob


# ---------- materials ----------
def node_mat(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except AttributeError:
        pass
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes["Principled BSDF"]


def principled(name, base, metallic=0.0, rough=0.5, coat=0.0, coat_rough=0.03, coat_tint=None):
    m, _, _, b = node_mat(name)
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = coat_rough
    if coat_tint:
        b.inputs["Coat Tint"].default_value = (*coat_tint, 1)
    return m


def candy():
    """Metallic red base with flake bump under a tinted clear coat."""
    m, n, l, b = node_mat("candy apple")
    b.inputs["Base Color"].default_value = (0.36, 0.003, 0.02, 1)
    b.inputs["Metallic"].default_value = 0.8
    b.inputs["Roughness"].default_value = 0.3
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Coat Tint"].default_value = (1.0, 0.25, 0.3, 1)
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2500.0
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def wood(name, light, dark, rough, scale=6.0):
    """Lengthwise grain from a distorted wave texture on generated coordinates."""
    m, n, l, b = node_mat(name)
    tc = n.new("ShaderNodeTexCoord")
    wave = n.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "Y"
    wave.inputs["Scale"].default_value = scale
    wave.inputs["Distortion"].default_value = 4.0
    wave.inputs["Detail"].default_value = 3.0
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].color = (*light, 1)
    l.new(tc.outputs["Generated"], wave.inputs["Vector"])
    l.new(wave.outputs["Color"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    return m


M = {
    "candy": candy(),
    "birch": wood("oiled birch", (0.74, 0.56, 0.36), (0.56, 0.39, 0.23), 0.45),
    "board": wood("stained fretboard", (0.07, 0.035, 0.02), (0.03, 0.015, 0.01), 0.8, 10.0),
    "acrylic": principled("black acrylic", (0.008, 0.008, 0.01), rough=0.18),
    "satin": principled("satin black", (0.012, 0.012, 0.014), rough=0.35),
    "chrome": principled("chrome", (0.92, 0.92, 0.94), metallic=1.0, rough=0.1),
    "nickel": principled("nickel frets", (0.82, 0.8, 0.76), metallic=1.0, rough=0.2),
    "rubber": principled("rubber strings", (0.015, 0.015, 0.016), rough=0.55),
    "pearl": principled("dots", (0.86, 0.83, 0.76), rough=0.25),
    "floor": principled("backdrop", (0.42, 0.41, 0.4), rough=0.9),
}


# ---------- geometry helpers ----------
def curve_solid(name, pts, z0, z1, bevel, mat):
    """Closed 2D outline extruded from z0 to z1 with rounded edges of radius `bevel` (mm).
    The bevel grows outward, so pass an outline already inset by `bevel`."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.bevel_depth = bevel * MM
    cu.bevel_resolution = 4
    cu.extrude = max((z1 - z0) / 2 - bevel, 0.01) * MM
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, (x, y) in enumerate(pts):
        v = V(x, y, 0)
        sp.points[i].co = (v.x, v.y, 0, 1)
    sp.use_cyclic_u = True
    sp.use_smooth = True
    cu.materials.append(M[mat])
    ob = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(ob)
    ob.location.z = (z0 + z1) / 2 * MM
    return keep(ob)


def box(name, x, y, z, sx, sy, sz, mat, bevel=0.3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=V(x, y, z))
    ob = bpy.context.object
    ob.name = name
    ob.scale = (sx * MM, sy * MM, sz * MM)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = ob.modifiers.new("bevel", "BEVEL")
        mod.width = bevel * MM
        mod.segments = 3
    ob.data.materials.append(M[mat])
    return keep(ob)


def cyl(name, x, y, z, r, depth, mat, axis="Z", verts=48, bevel=0.0):
    rot = {"Z": (0, 0, 0), "X": (0, math.pi / 2, 0), "Y": (math.pi / 2, 0, 0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(radius=r * MM, depth=depth * MM, location=V(x, y, z), rotation=rot, vertices=verts)
    ob = bpy.context.object
    ob.name = name
    if bevel:
        mod = ob.modifiers.new("bevel", "BEVEL")
        mod.width = bevel * MM
        mod.segments = 3
        mod.limit_method = "ANGLE"
    ob.data.materials.append(M[mat])
    for p in ob.data.polygons:
        p.use_smooth = True
    return keep(ob)


def tube(name, pts, r, mat):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r * MM
    cu.bevel_resolution = 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (p.x, p.y, p.z, 1)
    sp.use_smooth = True
    cu.materials.append(M[mat])
    ob = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(ob)
    return keep(ob)


def round_rect(x0, x1, half, r, inset=0.0, n=8):
    x0, x1, half, r = x0 + inset, x1 - inset, half - inset, max(r - inset, 0.5)
    pts = []
    for cx, cy, a0 in ((x1 - r, -half + r, -90), (x1 - r, half - r, 0), (x0 + r, half - r, 90), (x0 + r, -half + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def close_neck_notch(pts):
    """The traced SR outline has a notch where its neck was. Our layers A and B fill it,
    so for the finished body close it with a straight line under the neck."""
    lo, hi = NK["heel_x"] - 5, NK["bass_root_x"] + 5
    return [p for p in pts if not (lo <= p[0] <= hi and abs(p[1]) <= 26)]


# ---------- the bass ----------
body_pts = close_neck_notch(G["body_inset4"])
curve_solid("body", body_pts, 0, 30, 4, "candy")
curve_solid("headstock", G["head"], 18, 30, 1.5, "candy")

fe = NK["fretboard_end_x"]
curve_solid("fretboard", [(fe, -hw(fe)), (NUT, -NK["nut_half"]), (NUT, NK["nut_half"]), (fe, hw(fe))], 30, 36, 0.6, "board")

# Carved neck back: half-ellipse section following the taper.
NX, NT, x0, x1 = 60, 32, NK["heel_x"] - 2, NUT + 1
verts, faces = [], []
for i in range(NX + 1):
    x = x0 + (x1 - x0) * i / NX
    w = hw(x) - 0.3
    for j in range(NT + 1):
        th = math.pi * j / NT
        verts.append(V(x, w * math.cos(th), 30 - 12 * math.sin(th)))
for i in range(NX):
    for j in range(NT):
        a = i * (NT + 1) + j
        b = a + NT + 1
        faces.append((a, b, b + 1, a + 1))
me = bpy.data.meshes.new("neck")
me.from_pydata([tuple(v) for v in verts], [], faces)
me.update()
for p in me.polygons:
    p.use_smooth = True
me.materials.append(M["birch"])
neck = bpy.data.objects.new("neck", me)
scene.collection.objects.link(neck)
keep(neck)

for n in range(0, G["frets"] + 1):
    x = fret_x(n)
    box(f"fret{n}", x, 0, 36.6, 2.2, 2 * hw(x) - 0.4, 1.2, "nickel", bevel=0.4)
for n in (3, 5, 7, 9, 15, 17, 19):
    cyl(f"dot{n}", (fret_x(n - 1) + fret_x(n)) / 2, 0, 36.05, 2.4, 0.2, "pearl")
for y in (-9, 9):
    cyl(f"dot12{y}", (fret_x(11) + fret_x(12)) / 2, y, 36.05, 2.4, 0.2, "pearl")
box("comb", NUT + 4, 0, 33.5, 4, 2 * NK["nut_half"] - 2, 7, "acrylic")

# Bridge, saddle, pickup covers with pole pieces, knob.
BR = G["bridge"]
curve_solid("bridge", round_rect(BR["x0"], BR["x1"], BR["half"], 4, inset=1.2), 30, 38, 1.2, "acrylic")
box("saddle", SADDLE, 0, 41.5, 3, 62, 7, "acrylic", bevel=0.6)


def string_y(k, x):
    return BR_Y[k] + (x - SADDLE) / (NUT - SADDLE) * (NUT_Y[k] - BR_Y[k])


for i, p in enumerate(G["pickups"]):
    curve_solid(f"cover{i}", round_rect(p["x0"], p["x1"], p["half"], 6, inset=1.0), 30, 33, 1.0, "acrylic")
    cx = (p["x0"] + p["x1"]) / 2
    for dx in (-5, 5):
        for k in range(4):
            cyl(f"pole{i}{dx}{k}", cx + dx, string_y(k, cx + dx), 33.05, 1.4, 0.3, "chrome", verts=24)
kx, ky = G["knob"]
cyl("knob", kx, ky, 35.5, 8.5, 11, "satin", bevel=1.2)
cyl("knob_cap", kx, ky, 41.1, 7.2, 0.4, "acrylic")


def head_edge(x, sign):
    best = 0
    for px, py in G["head"]:
        if abs(px - x) < 3 and py * sign > best:
            best = py * sign
    return best


# Tuners: post and bushing on the face, gear housing behind, shaft and key out the side.
for k, (px, py) in enumerate(G["posts"]):
    s = -1 if py < 0 else 1
    edge = head_edge(px, s)
    cyl(f"bushing{k}", px, py, 30.75, 6, 1.5, "chrome", bevel=0.4)
    cyl(f"post{k}", px, py, 37, 4, 14, "chrome", bevel=0.5)
    box(f"housing{k}", px, py, 14, 18, 18, 8, "chrome", bevel=1.5)
    length = edge + 9 - abs(py)
    cyl(f"shaft{k}", px, py + s * length / 2, 14, 1.6, length, "chrome", axis="Y")
    box(f"key{k}", px, s * (edge + 14), 14, 3, 12, 15, "chrome", bevel=1.2)

# Output jack at the tail, strap button on the horn tip.
tail = min(G["body"], key=lambda p: p[0])
horn = max(G["body"], key=lambda p: p[0])
cyl("jack", tail[0] - 3, tail[1], 15, 6, 8, "chrome", axis="X", bevel=0.6)
cyl("strap_button", horn[0] + 1, horn[1], 15, 4, 7, "satin", axis="X", bevel=1)

# Strings: anchor in the bridge, over the saddle, over the zero fret, to the post.
for k in range(4):
    r = WIDTH[k] / 2
    px, py = G["posts"][k]
    pts = [V(BR["x0"] + 7, BR_Y[k], 37.6), V(SADDLE, BR_Y[k], 45 + r), V(NUT, NUT_Y[k], 37.2 + r), V(px, py, 40)]
    tube(f"string{k}", pts, r, "rubber")
    bpy.ops.mesh.primitive_torus_add(major_radius=(4 + r) * MM, minor_radius=r * MM, location=V(px, py, 40))
    t = bpy.context.object
    t.data.materials.append(M["rubber"])
    keep(t)

# Optional bare-wood stencil text through the painted headstock face (SR logo position).
bpy.ops.object.text_add(location=V(NUT + 143, 0, 30.02), rotation=(0, 0, math.pi / 2))
name = bpy.context.object
name.data.body = "MINI SR"
name.data.size = 7 * MM
name.data.extrude = 0.02 * MM
name.data.align_x = "CENTER"
name.data.align_y = "CENTER"
name.data.materials.append(M["birch"])
keep(name)

# ---------- studio ----------
root = bpy.data.objects.new("bass_root", None)
scene.collection.objects.link(root)
root.location = (CX, 0, 0)
bpy.context.view_layer.update()  # parent matrix must be current before re-parenting
for ob in PARTS:
    mw = ob.matrix_world.copy()
    ob.parent = root
    ob.matrix_world = mw

bpy.ops.mesh.primitive_plane_add(size=8, location=(CX, 0, -0.0005))
floor = bpy.context.object
floor.data.materials.append(M["floor"])

world = bpy.data.worlds.new("studio")
scene.world = world
try:
    world.use_nodes = True
except AttributeError:
    pass
env = world.node_tree.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(bpy.utils.system_resource("DATAFILES", path="studiolights/world"), "studio.exr"))
bg = world.node_tree.nodes["Background"]
bg.inputs["Strength"].default_value = 0.3
world.node_tree.links.new(env.outputs["Color"], bg.inputs["Color"])

target = bpy.data.objects.new("target", None)
scene.collection.objects.link(target)
target.location = (CX - 0.05, 0, 0.02)


def area(name, loc, power, size, size_y=None):
    lt = bpy.data.lights.new(name, "AREA")
    lt.energy = power
    lt.shape = "RECTANGLE"
    lt.size = size
    lt.size_y = size_y or size
    ob = bpy.data.objects.new(name, lt)
    scene.collection.objects.link(ob)
    ob.location = loc
    c = ob.constraints.new("TRACK_TO")
    c.target = target
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    return ob


area("key", (CX - 0.45, -0.55, 1.1), 170, 1.2, 0.8)
area("fill", (CX + 0.6, -0.9, 0.6), 55, 1.6, 1.0)
area("rim", (CX + 0.2, 0.9, 0.7), 130, 1.4, 0.5)

cam_data = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
look = cam.constraints.new("TRACK_TO")
look.track_axis = "TRACK_NEGATIVE_Z"
look.up_axis = "UP_Y"

# ---------- render settings ----------
scene.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "OPTIX"
    scene.cycles.device = "GPU"
except Exception as e:  # CPU fallback keeps the script usable anywhere
    print("GPU setup failed, using CPU:", e)
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = True
try:
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.denoising_use_gpu = True
except Exception:
    pass
scene.view_settings.view_transform = "Standard"  # AgX pushes saturated reds toward orange
scene.view_settings.exposure = -2.7
scene.render.image_settings.file_format = "PNG"


def set_cam(loc, aim, lens=50, ortho=None, fstop=None, res=(1920, 1080)):
    cam.location = loc
    target_cam = bpy.data.objects.get("aim") or bpy.data.objects.new("aim", None)
    if target_cam.name not in scene.collection.objects:
        scene.collection.objects.link(target_cam)
    target_cam.location = aim
    look.target = target_cam
    look.mute = ortho is not None
    if ortho:
        cam.rotation_euler = (0, 0, 0)  # straight down, +X right, bass side (+Y) up
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = ortho
    else:
        cam_data.type = "PERSP"
        cam_data.lens = lens
    cam_data.dof.use_dof = fstop is not None
    if fstop:
        cam_data.dof.focus_object = target_cam
        cam_data.dof.aperture_fstop = fstop
    scene.render.resolution_x, scene.render.resolution_y = res


def shoot(name):
    scene.render.filepath = os.path.join(OUT_DIR, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("WROTE", scene.render.filepath, flush=True)


for shot in SHOTS:
    if shot == "flatlay":
        set_cam((CX, 0.0001, 1.6), (CX, 0, 0), ortho=0.78, res=(2400, 1000))
        shoot("flatlay_top")
    elif shot == "hero":
        set_cam((CX - 0.22, -0.78, 0.5), (CX - 0.06, 0.0, 0.02), lens=58, fstop=5.6)
        shoot("hero")
    elif shot == "headstock":
        set_cam((NUT * MM + 0.02, -0.24, 0.2), (NUT * MM + 0.12, 0, 0.03), lens=85, fstop=4)
        shoot("headstock")
    elif shot == "body":
        set_cam((0.02, -0.34, 0.3), (0.13, 0.0, 0.03), lens=70, fstop=4)
        shoot("body_closeup")
    elif shot.startswith("turntable"):
        frames = int(shot.split(":")[1]) if ":" in shot else 72
        set_cam((CX - 0.1, -0.95, 0.55), (CX, 0, 0.02), lens=50, res=(1280, 720))
        tdir = os.path.join(OUT_DIR, "turntable")
        os.makedirs(tdir, exist_ok=True)
        for i in range(frames):
            root.rotation_euler.z = 2 * math.pi * i / frames
            scene.render.filepath = os.path.join(tdir, f"f{i:03d}.png")
            bpy.ops.render.render(write_still=True)
            print("FRAME", i + 1, "/", frames, flush=True)
        root.rotation_euler.z = 0

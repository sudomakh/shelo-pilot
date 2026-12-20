"""Emu (Tales ep24 Great Emu War): readable silhouette at 540x960.
Bulky shaggy body (scaled UV sphere, displaced verts), long S-curve neck
(tube_path), small head + pointed beak, two long legs in running stride
(one forward bent, one back), three-toe feet. X forward, Z up, ground 0,
total height ~1.7 m. Materials: feather (grey-brown), feather_dark, leg, beak.
    blender -b --python build_emu_bird.py -- <out dir>"""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, cyl, tube_path, bm_for, finish, export, root  # noqa: E402

OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("feather", "#6e5b47", .95)
mat("feather_dark", "#4c3d2f", .95)
mat("leg", "#8a7a68", .8)
mat("beak", "#3a332c", .6)
parent = root("emu_bird")

# --- body: scaled sphere with shaggy displacement, centre (0,0,1.05) ---
bm = bm_for("feather")
t = bmesh.new()
bmesh.ops.create_uvsphere(t, u_segments=24, v_segments=16, radius=1.0)
rnd = random.Random(7)
for v in t.verts:
    n = v.co.normalized()
    v.co = Vector((v.co.x * 0.55, v.co.y * 0.34, v.co.z * 0.42)) + n * rnd.uniform(-0.03, 0.05)
    v.co += Vector((0, 0, 1.05))
from _blender_kit import merge  # noqa: E402
merge(bm, t)
# drooping feather skirt at rear (emus look shaggy at the back)
t = bmesh.new()
bmesh.ops.create_cone(t, cap_ends=True, segments=16, radius1=0.30, radius2=0.10, depth=0.55)
bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Vector((0, 0, 1)).rotation_difference(Vector((-0.7, 0, -0.7)).normalized()).to_matrix(), verts=t.verts)
bmesh.ops.translate(t, vec=(-0.48, 0, 0.92), verts=t.verts)
merge(bm_for("feather_dark"), t)

# --- neck: S-curve tube from chest up to head ---
tube_path(bm_for("feather_dark"),
          [(0.38, 0, 1.05), (0.52, 0, 1.28), (0.46, 0, 1.48), (0.55, 0, 1.62)],
          0.055, seg=10)
# --- head: small elongated sphere + beak cone ---
t = bmesh.new()
bmesh.ops.create_uvsphere(t, u_segments=16, v_segments=12, radius=1.0)
for v in t.verts:
    v.co = Vector((v.co.x * 0.13, v.co.y * 0.075, v.co.z * 0.085)) + Vector((0.62, 0, 1.66))
merge(bm_for("feather_dark"), t)
cyl(bm_for("beak"), (0.78, 0, 1.64), (1, 0, -0.15), 0.032, 0.17, seg=10, r2=0.006)

# --- legs: running stride. Hip at z=0.72. Front leg bent forward, back leg extended. ---
def leg(hip, knee, ankle, toe):
    bm = bm_for("leg")
    tube_path(bm, [hip, knee], 0.045, seg=8)          # thigh (feathered, thicker)
    tube_path(bm, [knee, ankle], 0.026, seg=8)        # shin
    for dy in (-0.07, 0.0, 0.07):                     # three toes
        tube_path(bm, [ankle, (toe[0], toe[1] + dy, 0.02)], 0.016, seg=6)
leg((0.05, 0.13, 0.78), (0.34, 0.14, 0.48), (0.22, 0.14, 0.10), (0.40, 0.14, 0.02))
leg((-0.05, -0.13, 0.78), (-0.30, -0.14, 0.44), (-0.52, -0.14, 0.16), (-0.36, -0.14, 0.02))

finish(parent, smooth_mats=("feather", "feather_dark", "leg", "beak"))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "emu_bird.glb"))

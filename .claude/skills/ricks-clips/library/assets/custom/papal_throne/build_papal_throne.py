"""Papal throne (Tales ep25 Cadaver Synod): dais steps, red cushion seat,
tall arched back panel with gold trim, finial posts, cross on top.
X forward (sitter faces +X... place rot turns it), Z up, ground 0, ~2.5 m tall.
    blender -b --python build_papal_throne.py -- <out dir>"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, box, cyl, prism_yz, merge, bm_for, finish, export, root
OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("darkwood", "#4a2f1d", .8); mat("gold", "#c9a227", .35, .8)
mat("cushion", "#7a1f24", .9); mat("stone", "#8d8578", .95)
parent = root("papal_throne")
# dais: two wide stone steps (front at +X)
box(bm_for("stone"), (0.35, 0, 0.09), (2.0, 2.2, 0.18))
box(bm_for("stone"), (0.15, 0, 0.27), (1.6, 1.8, 0.18))
# seat block + cushion (seat top z=0.78)
box(bm_for("darkwood"), (-0.1, 0, 0.55), (0.85, 1.05, 0.42))
box(bm_for("cushion"), (-0.05, 0, 0.80), (0.8, 0.95, 0.10))
# armrests
for sy in (-0.58, 0.58):
    box(bm_for("darkwood"), (-0.05, sy, 1.02), (0.85, 0.12, 0.09))
    box(bm_for("darkwood"), (0.28, sy, 0.82), (0.10, 0.12, 0.36))
# tall arched back panel (profile in Y-Z, extruded along X at back)
prof = [(-0.62, 0.36), (0.62, 0.36), (0.62, 1.85), (0.42, 2.28), (0.0, 2.45), (-0.42, 2.28), (-0.62, 1.85)]
prism_yz(bm_for("darkwood"), prof, -0.62, -0.48)
prof2 = [(-0.48, 0.95), (0.48, 0.95), (0.48, 1.82), (0.30, 2.16), (0.0, 2.30), (-0.30, 2.16), (-0.48, 1.82)]
prism_yz(bm_for("cushion"), prof2, -0.48, -0.43)
# gold trim posts + finial spheres
for sy in (-0.62, 0.62):
    cyl(bm_for("gold"), (-0.55, sy, 1.25), (0, 0, 1), 0.045, 1.85, seg=10)
    t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=14, v_segments=10, radius=0.09)
    bmesh.ops.translate(t, vec=(-0.55, sy, 2.24), verts=t.verts); merge(bm_for("gold"), t)
# gold cross on top
box(bm_for("gold"), (-0.55, 0, 2.62), (0.05, 0.05, 0.36))
box(bm_for("gold"), (-0.55, 0, 2.66), (0.05, 0.24, 0.05))
finish(parent, smooth_mats=("gold",))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "papal_throne.glb"))

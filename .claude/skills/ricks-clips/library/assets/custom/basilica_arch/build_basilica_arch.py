"""Basilica backdrop (Tales ep25): dark stone wall panel with three arched
window insets (pale gold), two columns with capitals, arch band on top.
~8 m wide (Y), ~5.2 m tall, thin in X. Front faces -X (toward camera at -Y
in place space after rot). Ground 0.
    blender -b --python build_basilica_arch.py -- <out dir>"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, box, cyl, prism_yz, merge, bm_for, finish, export, root
OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("wall", "#4e463c", .95); mat("wall_dark", "#3a342c", .95)
mat("window", "#d8b96a", .6); mat("column", "#6b6154", .9); mat("gold", "#c9a227", .4, .7)
parent = root("basilica_arch")
# main wall
box(bm_for("wall"), (0, 0, 2.6), (0.5, 8.4, 5.2))
box(bm_for("wall_dark"), (-0.28, 0, 0.35), (0.12, 8.4, 0.7))
# three arched windows (profile Y-Z extruded X), pale gold, on front face x=-0.25
for cy in (-2.6, 0.0, 2.6):
    prof = [(cy-0.55, 2.2), (cy+0.55, 2.2), (cy+0.55, 3.9), (cy+0.3, 4.35), (cy, 4.5), (cy-0.3, 4.35), (cy-0.55, 3.9)]
    prism_yz(bm_for("window"), prof, -0.34, -0.26)
    # mullion cross bars
    box(bm_for("wall_dark"), (-0.36, cy, 3.3), (0.05, 0.08, 2.1))
    box(bm_for("wall_dark"), (-0.36, cy, 3.3), (0.05, 1.05, 0.08))
# columns in front
for cy in (-3.6, -1.3, 1.3, 3.6):
    cyl(bm_for("column"), (-0.75, cy, 2.3), (0, 0, 1), 0.24, 4.6, seg=14)
    box(bm_for("column"), (-0.75, cy, 4.75), (0.72, 0.72, 0.3))
    box(bm_for("column"), (-0.75, cy, 0.18), (0.72, 0.72, 0.36))
# arch band / entablature + gold trim line
box(bm_for("wall_dark"), (-0.55, 0, 5.05), (0.9, 8.6, 0.35))
box(bm_for("gold"), (-0.98, 0, 4.86), (0.06, 8.6, 0.07))
finish(parent, smooth_mats=("column",))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "basilica_arch.glb"))

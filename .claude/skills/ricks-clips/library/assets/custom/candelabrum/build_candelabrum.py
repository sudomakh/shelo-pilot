"""Candelabrum (Tales ep25): iron pole, three arms, cream candles with
orange flame cones. ~1.7 m tall, ground 0.
    blender -b --python build_candelabrum.py -- <out dir>"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, box, cyl, tube_path, merge, bm_for, finish, export, root
OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("iron", "#2e2a26", .6, .4); mat("candle", "#efe3c8", .8); mat("flame", "#f59a2e", .5)
parent = root("candelabrum")
cyl(bm_for("iron"), (0, 0, 0.05), (0, 0, 1), 0.22, 0.10, seg=14)
cyl(bm_for("iron"), (0, 0, 0.75), (0, 0, 1), 0.035, 1.4, seg=10)
for dy in (-0.34, 0.34):
    tube_path(bm_for("iron"), [(0, 0, 1.18), (0, dy*0.7, 1.22), (0, dy, 1.38)], 0.025, seg=8)
for cy, cz in ((-0.34, 1.38), (0.0, 1.45), (0.34, 1.38)):
    cyl(bm_for("iron"), (0, cy, cz+0.03), (0, 0, 1), 0.07, 0.06, seg=12)
    cyl(bm_for("candle"), (0, cy, cz+0.16), (0, 0, 1), 0.032, 0.22, seg=10)
    cyl(bm_for("flame"), (0, cy, cz+0.33), (0, 0, 1), 0.028, 0.13, seg=10, r2=0.004)
finish(parent, smooth_mats=("iron", "candle", "flame"))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "candelabrum.glb"))

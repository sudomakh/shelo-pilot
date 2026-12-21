"""Stone coffin/sarcophagus (Tales ep25): tapered stone box, lid ajar
(rotated, offset), gold cross on lid. ~2.1 m long along X, ground 0.
    blender -b --python build_stone_coffin.py -- <out dir>"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, box, prism, merge, bm_for, finish, export, root
OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("stone", "#7d7668", .95); mat("stone_dark", "#5c564c", .95); mat("gold", "#c9a227", .35, .8)
parent = root("stone_coffin")
# tapered body: profile X-Z extruded along Y (wider at head +X end via two boxes)
box(bm_for("stone"), (0, 0, 0.30), (2.1, 0.85, 0.60))
box(bm_for("stone_dark"), (0, 0, 0.06), (2.25, 1.0, 0.12))
box(bm_for("stone_dark"), (0, 0, 0.62), (2.2, 0.95, 0.08))
# dark hollow top inset
box(bm_for("stone_dark"), (0, 0, 0.655), (1.9, 0.68, 0.03))
# lid ajar: slab rotated about Y axis, slid toward -X, resting tilted
rot = Matrix.Rotation(math.radians(-9), 3, 'Y')
box(bm_for("stone"), (-0.55, 0.12, 0.86), (1.7, 0.92, 0.10), rot=rot)
# gold cross on lid (approx follow tilt)
box(bm_for("gold"), (-0.62, 0.12, 0.97), (0.55, 0.09, 0.04), rot=rot)
box(bm_for("gold"), (-0.62, 0.12, 0.97), (0.09, 0.42, 0.04), rot=rot)
finish(parent)
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "stone_coffin.glb"))

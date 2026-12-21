"""Rabbit (Tales ep27 Mary Toft): plump body, head, two long upright ears
with pink inners, fluffy white tail, front paws, big hind feet, dark eyes.
X forward, Z up, ground 0, ~0.62 m long, ears to ~0.72 m.
    blender -b --python build_rabbit_prop.py -- <out dir>"""
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, cyl, tube_path, bm_for, merge, finish, export, root  # noqa: E402
OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("fur", "#8d8578", .95); mat("fur_light", "#d8d2c4", .95)
mat("pink", "#d99a9a", .8); mat("eye", "#1c1a18", .4)
parent = root("rabbit_prop")
def sphere(matname, c, s, seg=20):
    t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=seg, v_segments=max(8, seg*2//3), radius=1.0)
    for v in t.verts:
        v.co = Vector((v.co.x*s[0], v.co.y*s[1], v.co.z*s[2])) + Vector(c)
    merge(bm_for(matname), t)
sphere("fur", (-0.05, 0, 0.30), (0.34, 0.24, 0.26))          # body
sphere("fur_light", (0.02, 0, 0.20), (0.28, 0.20, 0.18))     # belly
sphere("fur", (0.30, 0, 0.42), (0.17, 0.15, 0.16))           # head
sphere("fur_light", (0.42, 0, 0.36), (0.09, 0.09, 0.08))     # muzzle
sphere("pink", (0.50, 0, 0.40), (0.025, 0.03, 0.025))        # nose
sphere("fur_light", (-0.38, 0, 0.36), (0.10, 0.10, 0.10))    # tail
for sy in (1, -1):
    # long upright ear, slight outward tilt: tapered cylinder + pink inner
    cyl(bm_for("fur"), (0.26, sy*0.09, 0.66), (-0.12, sy*0.18, 1), 0.055, 0.42, seg=12, r2=0.028)
    cyl(bm_for("pink"), (0.285, sy*0.085, 0.66), (-0.12, sy*0.18, 1), 0.032, 0.34, seg=10, r2=0.016)
    sphere("eye", (0.40, sy*0.11, 0.47), (0.028, 0.028, 0.028), seg=10)
    tube_path(bm_for("fur"), [(0.22, sy*0.13, 0.22), (0.30, sy*0.14, 0.05)], 0.045, seg=8)   # front leg
    sphere("fur", (0.34, sy*0.14, 0.045), (0.09, 0.05, 0.04))                                # front paw
    sphere("fur", (-0.12, sy*0.22, 0.07), (0.20, 0.07, 0.06))                                # hind foot
finish(parent, smooth_mats=("fur", "fur_light", "pink", "eye"))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "rabbit_prop.glb"))

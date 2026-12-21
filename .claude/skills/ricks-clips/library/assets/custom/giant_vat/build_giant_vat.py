"""Giant porter vat (Tales ep26 London Beer Flood): huge wooden cylinder
with vertical stave shading bands, dark iron hoops, open dark top surface
of porter, one hoop slipped/broken at front. Z up, ground 0, ~3.4 m tall,
radius 1.6 m.
    blender -b --python build_giant_vat.py -- <out dir>"""
import bpy, bmesh, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _blender_kit import reset, mat, box, cyl, merge, bm_for, finish, export, root

OUT = sys.argv[sys.argv.index("--") + 1]
reset()
mat("vatwood", "#7a5a38", .9); mat("vatwood_dark", "#5d422a", .9)
mat("iron", "#2e2c2a", .5, .7); mat("porter", "#241610", .25)
parent = root("giant_vat")
# body: slightly tapered cylinder
cyl(bm_for("vatwood"), (0, 0, 1.7), (0, 0, 1), 1.55, 3.4, seg=28, r2=1.42)
# vertical stave ribs
for i in range(18):
    a = i / 18 * 2 * math.pi
    x, y = math.cos(a) * 1.53, math.sin(a) * 1.53
    box(bm_for("vatwood_dark"), (x, y, 1.7), (0.09, 0.09, 3.36))
# iron hoops (thin wide cylinders slightly proud of body)
for z, r in ((0.35, 1.60), (1.15, 1.58), (1.95, 1.55), (2.75, 1.51), (3.30, 1.47)):
    cyl(bm_for("iron"), (0, 0, z), (0, 0, 1), r, 0.14, seg=28)
# slipped broken hoop hanging at front-bottom
cyl(bm_for("iron"), (0.9, -1.25, 0.28), (0.3, 0.2, 1), 0.85, 0.12, seg=20)
# dark porter surface near top
cyl(bm_for("porter"), (0, 0, 3.32), (0, 0, 1), 1.38, 0.08, seg=28)
# top rim
cyl(bm_for("vatwood_dark"), (0, 0, 3.42), (0, 0, 1), 1.46, 0.10, seg=28, r2=1.40)
finish(parent, smooth_mats=("vatwood", "iron", "porter"))
os.makedirs(OUT, exist_ok=True)
export(os.path.join(OUT, "giant_vat.glb"))

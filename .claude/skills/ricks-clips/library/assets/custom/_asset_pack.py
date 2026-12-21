"""Tales In Sticks asset pack 2026-12-22 (user order: background + other 3D assets).
Shared builders for the pack's custom assets; each asset folder has a thin
build_<id>.py wrapper calling build("<id>", OUT). Conventions as _blender_kit:
X forward, Y width, Z up, ground Z=0, metres, human scale ~1.7 m.
Readable silhouettes at 540x960, low-poly, Cycles-CPU friendly.
ASSETS registry: id -> (group, category, tier, name, description)."""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _blender_kit import reset, mat, box, cyl, torus, prism, prism_yz, tube_path, merge, bm_for, finish, export, root, MATS, srgb  # noqa: E402

# ---------- helpers ----------
def B(m, c, s, rotz=0.0, rotx=0.0, roty=0.0):
    r = None
    if rotz or rotx or roty:
        r = Matrix.Rotation(math.radians(rotz), 3, 'Z') @ Matrix.Rotation(math.radians(roty), 3, 'Y') @ Matrix.Rotation(math.radians(rotx), 3, 'X')
    box(bm_for(m), c, s, rot=r)

def C(m, c, axis, r, h, seg=16, r2=None):
    cyl(bm_for(m), c, axis, r, h, seg=seg, r2=r2)

def S(m, c, s, seg=18, jitter=0.0, seed=3):
    t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=seg, v_segments=max(8, seg * 2 // 3), radius=1.0)
    rnd = random.Random(seed)
    for v in t.verts:
        n = v.co.normalized()
        v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2])) + n * rnd.uniform(-jitter, jitter) + Vector(c)
    merge(bm_for(m), t)

def T(m, pts, r, seg=8):
    tube_path(bm_for(m), pts, r, seg=seg)

def emit(m, col, strength=2.0):
    b = MATS[m].node_tree.nodes["Principled BSDF"]
    for k in ("Emission Color", "Emission"):
        if k in b.inputs: b.inputs[k].default_value = (*srgb(col), 1)
    if "Emission Strength" in b.inputs: b.inputs["Emission Strength"].default_value = strength

def alpha(m, a):
    b = MATS[m].node_tree.nodes["Principled BSDF"]
    if "Alpha" in b.inputs: b.inputs["Alpha"].default_value = a
    try: MATS[m].surface_render_method = 'DITHERED'
    except Exception: pass

WOOD, WOOD_D, WOOD_L = "#7a5a38", "#543d26", "#9a7648"
STONE, STONE_D, PLASTER = "#8d8578", "#655d50", "#cbb99a"
IRON, BRASS, GOLD = "#2e2c2a", "#a87f2e", "#d9a92c"

def base_mats():
    mat("wood", WOOD, .9); mat("wood_dark", WOOD_D, .9); mat("wood_light", WOOD_L, .85)
    mat("stone", STONE, .95); mat("stone_dark", STONE_D, .95); mat("plaster", PLASTER, .95)
    mat("iron", IRON, .5, .7); mat("brass", BRASS, .35, .8); mat("gold", GOLD, .3, .85)
    mat("white", "#f2ede2", .9); mat("black", "#1c1a18", .8); mat("red", "#9c3324", .85)
    mat("cloth_blue", "#33506e", .95); mat("cloth_green", "#3f5c3a", .95)

# ---------- 1. environment kits ----------
def interior_room():
    base_mats(); mat("wall", "#b49b74", .95); mat("glass", "#cfe4ee", .15); emit("glass", "#ffe9b8", .55)
    mat("fire", "#ff7a26", .6); emit("fire", "#ff6a1a", 3.0); mat("curtain", "#7c2f2a", .95)
    B("wood_dark", (0, 0, -0.03), (6.4, 5.2, 0.06))                       # floor base
    for i in range(9): B("wood" if i % 2 else "wood_light", (0, -2.32 + i * .58, 0.005), (6.4, .54, .03))  # planks
    B("wall", (-3.2, 0, 1.7), (.18, 5.2, 3.4))                            # back wall (X-)
    B("wall", (0, 2.6, 1.7), (6.4, .18, 3.4))                             # side wall (Y+)
    B("wood_dark", (-3.08, 0, .12), (.06, 5.2, .24)); B("wood_dark", (0, 2.48, .12), (6.4, .06, .24))  # skirting
    # window on back wall + light shaft
    B("wood_dark", (-3.08, -1.2, 2.0), (.1, 1.3, 1.7)); B("glass", (-3.02, -1.2, 2.0), (.04, 1.1, 1.5))
    B("wood_dark", (-3.0, -1.2, 2.0), (.05, .07, 1.5)); B("wood_dark", (-3.0, -1.2, 2.0), (.05, 1.1, .07))
    B("curtain", (-2.95, -1.95, 2.05), (.08, .28, 1.8)); B("curtain", (-2.95, -.45, 2.05), (.08, .28, 1.8))
    mat("shaft", "#ffe9b8", 1.0); emit("shaft", "#ffe9b8", .35); alpha("shaft", .07)
    B("shaft", (-1.7, -1.2, 1.35), (2.9, 1.0, .3), roty=24)
    # door on side wall
    B("wood_dark", (1.9, 2.48, 1.1), (1.06, .1, 2.2)); B("wood", (1.9, 2.42, 1.05), (.92, .06, 2.05))
    B("wood_dark", (1.9, 2.38, 1.55), (.7, .03, .8)); B("wood_dark", (1.9, 2.38, .55), (.7, .03, .8))
    S("brass", (1.55, 2.36, 1.05), (.05, .05, .05))
    # fireplace on back wall
    B("stone", (-2.85, 1.35, .75), (.7, 1.7, 1.5)); B("stone_dark", (-2.45, 1.35, .45), (.25, .95, .9))
    B("black", (-2.5, 1.35, .42), (.3, .8, .8)); B("wood_dark", (-2.8, 1.35, 1.58), (.85, 1.95, .14))
    C("wood_dark", (-2.45, 1.2, .14), (0, 1, .2), .07, .6); C("wood_dark", (-2.45, 1.5, .14), (0, 1, -.2), .07, .6)
    S("fire", (-2.45, 1.35, .34), (.16, .3, .3), jitter=.05)
    B("stone", (-2.55, 1.35, .03), (1.1, 2.0, .06))
    # picture frame on side wall
    B("gold", (-1.2, 2.47, 2.1), (1.1, .07, .85)); B("cloth_blue", (-1.2, 2.43, 2.1), (.95, .04, .7))

def church_interior():
    base_mats(); mat("wall", "#a99a80", .95)
    for name, col in (("glass_red", "#b03a3a"), ("glass_blue", "#33549e"), ("glass_gold", "#e0a83c"), ("glass_teal", "#2e7d74")):
        mat(name, col, .2); emit(name, col, .9)
    mat("candle", "#f5e6c4", .7); emit("candle", "#ffb84d", 2.2)
    B("stone_dark", (0, 0, -0.03), (9, 7, .06))
    for i in range(7): B("stone" if i % 2 else "stone_dark", (0, -3 + i, .005), (9, .94, .03))
    B("wall", (-4.5, 0, 2.6), (.25, 7, 5.2))
    # stained-glass arched window in back wall
    B("stone_dark", (-4.34, 0, 3.1), (.12, 1.9, 3.6))
    cols = ["glass_red", "glass_blue", "glass_gold", "glass_teal"]
    for r in range(5):
        for c in range(3):
            B(cols[(r + c) % 4], (-4.26, -.56 + c * .56, 1.75 + r * .62), (.05, .48, .54))
    C("glass_gold", (-4.26, 0, 5.05), (1, 0, 0), .5, .06, seg=20)
    torus(bm_for("stone_dark"), (-4.24, 0, 5.05), (1, 0, 0), .55, .07, seg=24)
    # columns both sides
    for x in (-2.6, -.4, 1.8):
        for y in (-2.9, 2.9):
            C("stone", (x, y, 2.2), (0, 0, 1), .3, 4.4, seg=14)
            B("stone_dark", (x, y, .18), (.8, .8, .36)); B("stone_dark", (x, y, 4.5), (.85, .85, .3))
    # altar + cross + candles
    B("stone", (-3.6, 0, .55), (1.0, 2.6, 1.1)); B("white", (-3.6, 0, 1.16), (1.15, 2.8, .12))
    B("red", (-3.6, 0, .8), (1.06, .7, .75))
    B("gold", (-3.85, 0, 1.85), (.07, .09, 1.1)); B("gold", (-3.85, 0, 2.05), (.07, .55, .09))
    for y in (-1.05, 1.05):
        C("brass", (-3.45, y, 1.45), (0, 0, 1), .035, .5); S("candle", (-3.45, y, 1.76), (.045, .045, .09))
    # pews
    for x in (-.9, .5, 1.9):
        for y in (-1.55, 1.55):
            B("wood", (x, y, .48), (.42, 2.3, .09)); B("wood_dark", (x + .24, y, .78), (.08, 2.3, .68))
            B("wood_dark", (x, y - 1.05, .24), (.4, .09, .48)); B("wood_dark", (x, y + 1.05, .24), (.4, .09, .48))

def _townhouse(brick, roof_col, floors, seed):
    base_mats(); mat("brick", brick, .95); mat("roof", roof_col, .9)
    mat("glass", "#b9d2de", .2); emit("glass", "#ffd98f", .35)
    w, d, h = 3.4, 2.2, floors * 1.55 + .6
    B("brick", (0, 0, h / 2), (d, w, h))
    prism(bm_for("roof"), [(-d / 2 - .25, h), (d / 2 + .25, h), (0, h + 1.1)], -w / 2 - .2, w / 2 + .2)
    B("brick", (.5, .9, h + .75), (.45, .45, 1.1))
    rnd = random.Random(seed)
    for f in range(floors):
        for i, y in enumerate((-1.05, 0, 1.05)):
            if f == 0 and i == 1: continue
            z = 1.15 + f * 1.55
            B("white", (d / 2 + .02, y, z), (.07, .72, 1.05))
            B("glass", (d / 2 + .06, y, z), (.04, .58, .9))
            B("white", (d / 2 + .07, y, z), (.03, .05, .9))
    B("wood_dark", (d / 2 + .03, 0, .95), (.09, .95, 1.9))               # door
    B("stone", (d / 2 + .18, 0, .07), (.45, 1.2, .14))                   # step
    S("brass", (d / 2 + .1, .34, .95), (.045, .045, .045))
    B("stone_dark", (0, 0, .25), (d + .08, w + .08, .5))                 # plinth
    if rnd.random() < .9: B("wood_dark", (d / 2 + .3, -1.05, .55), (.5, .8, .07))  # stall board / sign

def street_townhouse_a(): _townhouse("#8a4a38", "#4a4038", 3, 11)
def street_townhouse_b(): _townhouse("#a08a68", "#6e3a2c", 2, 23)

def street_lamp():
    base_mats(); mat("lampglass", "#ffd98f", .3); emit("lampglass", "#ffc45e", 2.6)
    C("iron", (0, 0, .18), (0, 0, 1), .22, .36, seg=14, r2=.13)
    C("iron", (0, 0, 1.7), (0, 0, 1), .055, 3.1, seg=10)
    C("iron", (0, 0, 2.6), (0, 0, 1), .09, .12, seg=10)
    B("iron", (0, 0, 3.32), (.4, .4, .07))
    B("lampglass", (0, 0, 3.62), (.3, .3, .52))
    for sx in (-1, 1):
        for sy in (-1, 1): B("iron", (sx * .17, sy * .17, 3.62), (.045, .045, .56))
    C("iron", (0, 0, 4.02), (0, 0, 1), .34, .3, seg=4, r2=.03)
    S("iron", (0, 0, 4.24), (.05, .05, .08))

def cobblestone_ground():
    base_mats(); mat("cobble_a", "#7d766a", .95); mat("cobble_b", "#948b7c", .95); mat("cobble_c", "#6a6257", .95)
    B("stone_dark", (0, 0, -0.06), (8, 8, .1))
    rnd = random.Random(5)
    for ix in range(11):
        for iy in range(11):
            m = ("cobble_a", "cobble_b", "cobble_c")[(ix * 7 + iy * 3) % 3]
            S(m, (-3.6 + ix * .72 + rnd.uniform(-.05, .05), -3.6 + iy * .72 + rnd.uniform(-.05, .05), -.02),
              (.34, .3, .09), seg=10, jitter=.012, seed=ix * 31 + iy)

def _backdrop(bands, stars=0, sun=None):
    base_mats()
    # curved cyclorama: arc of vertical band panels, radius 14, behind X-
    for i, (col, z0, z1) in enumerate(bands):
        mat("sky%d" % i, col, 1.0); emit("sky%d" % i, col, .55)
    seg = 13
    for s in range(seg):
        a = math.radians(-52 + s * (104 / (seg - 1)))
        x, y = -math.cos(a) * 14, math.sin(a) * 14
        for i, (col, z0, z1) in enumerate(bands):
            B("sky%d" % i, (x, y, (z0 + z1) / 2), (.25, 3.4, z1 - z0), rotz=-math.degrees(a))
    if stars:
        mat("star", "#ffffff", 1.0); emit("star", "#ffffff", 2.0)
        rnd = random.Random(9)
        for _ in range(stars):
            a = math.radians(rnd.uniform(-48, 48)); z = rnd.uniform(4.5, 11)
            S("star", (-math.cos(a) * 13.7, math.sin(a) * 13.7, z), (.07, .07, .07), seg=6)
    if sun:
        col, y, z, r = sun; mat("sun", col, 1.0); emit("sun", col, 2.4)
        C("sun", (-13.1, y, z), (1, 0, 0), r, .2, seg=24)

def backdrop_dawn():
    _backdrop([("#e8a56b", 0, 2.2), ("#eec39a", 2.2, 4.6), ("#bcd3e2", 4.6, 12)], sun=("#ffd9a0", -3.5, 2.6, 1.1))
def backdrop_dusk():
    _backdrop([("#c65f3d", 0, 2.0), ("#8a4a5e", 2.0, 4.4), ("#3c3a5e", 4.4, 12)], sun=("#ff9a4d", 3.0, 1.9, 1.25))
def backdrop_night():
    _backdrop([("#1c2438", 0, 3.0), ("#141b2c", 3.0, 12)], stars=70, sun=("#e8ecf2", -4.5, 8.6, .8))
def backdrop_storm():
    _backdrop([("#5c6066", 0, 2.4), ("#454a50", 2.4, 5.0), ("#2f3338", 5.0, 12)])

def _ground(col_a, col_b, bumps=0, seed=4, plank=False):
    base_mats(); mat("g_a", col_a, .98); mat("g_b", col_b, .98)
    B("g_a", (0, 0, -0.05), (10, 10, .1))
    rnd = random.Random(seed)
    if plank:
        for i in range(12): B("g_b" if i % 2 else "g_a", (0, -4.6 + i * .84, .008), (10, .78, .025))
    for _ in range(bumps):
        S("g_b", (rnd.uniform(-4.7, 4.7), rnd.uniform(-4.7, 4.7), -.03),
          (rnd.uniform(.25, .7), rnd.uniform(.25, .7), .07), seg=10, jitter=.02, seed=rnd.randint(0, 999))

def ground_dirt(): _ground("#7d5f3d", "#93744c", bumps=26)
def ground_grass(): _ground("#5d7a3c", "#6f8f47", bumps=34, seed=6)
def ground_snow(): _ground("#e9eef2", "#f6f9fb", bumps=18, seed=8)
def ground_sand(): _ground("#d9b878", "#e8cc8f", bumps=22, seed=10)
def ground_woodfloor(): _ground("#8a6844", "#75552f", plank=True)

# ---------- 2. liquid / wave ----------
def wave_mesh():
    base_mats(); mat("wave", "#2e6d7d", .18); mat("wave_dark", "#1f4d5c", .22); mat("foam", "#eef6f4", .6)
    # curling wave: extruded profile (X-Z) along Y, crest curling toward +X
    prof = [(-2.6, 0), (-2.2, .8), (-1.6, 1.7), (-.8, 2.5), (.1, 3.0), (.9, 3.15), (1.5, 2.95),
            (1.75, 2.55), (1.45, 2.2), (1.0, 2.35), (1.15, 1.7), (1.5, .9), (2.0, 0)]
    prism(bm_for("wave"), prof, -2.4, 2.4)
    prof2 = [(-2.6, 0), (-2.35, .7), (-1.9, 1.45), (-1.25, 2.15), (-.45, 2.6), (.35, 2.75), (.95, 2.55),
             (1.1, 2.2), (.8, 2.0), (.65, 1.4), (.95, .7), (1.35, 0)]
    prism(bm_for("wave_dark"), prof2, -2.55, -2.4); prism(bm_for("wave_dark"), prof2, 2.4, 2.55)
    rnd = random.Random(12)
    for _ in range(46):  # foam blobs on crest + base
        y = rnd.uniform(-2.4, 2.4); t = rnd.random()
        if t < .6: x, z = rnd.uniform(.6, 1.7), rnd.uniform(2.5, 3.2)
        else: x, z = rnd.uniform(1.2, 2.5), rnd.uniform(.05, .5)
        S("foam", (x, y, z), (rnd.uniform(.1, .3),) * 3, seg=10, jitter=.03, seed=rnd.randint(0, 999))
    B("wave_dark", (.4, 0, .06), (5.6, 5.2, .12))  # flood sheet at base

def liquid_surface():
    base_mats(); mat("water", "#2e6d8a", .12); mat("water_light", "#4d93b5", .15); mat("foam", "#eef6f4", .6)
    B("water", (0, 0, -0.05), (10, 10, .1))
    rnd = random.Random(14)
    for _ in range(38):  # ripple ridges
        x, y = rnd.uniform(-4.6, 4.6), rnd.uniform(-4.6, 4.6)
        S("water_light", (x, y, -.01), (rnd.uniform(.5, 1.3), .16, .05), seg=12)
    for _ in range(16):
        S("foam", (rnd.uniform(-4.6, 4.6), rnd.uniform(-4.6, 4.6), .015), (rnd.uniform(.12, .3), .1, .03), seg=10)

def flood_plane():
    base_mats(); mat("flood", "#4a5d54", .15); mat("flood_light", "#677d70", .18); mat("foam", "#e8efe9", .6)
    B("flood", (0, 0, .16), (9, 9, .32))          # raised murky sheet, props sink into it
    rnd = random.Random(16)
    for _ in range(30):
        S("flood_light", (rnd.uniform(-4.3, 4.3), rnd.uniform(-4.3, 4.3), .315),
          (rnd.uniform(.4, 1.1), .15, .04), seg=12)
    for _ in range(20):
        S("foam", (rnd.uniform(-4.3, 4.3), rnd.uniform(-4.3, 4.3), .33), (rnd.uniform(.1, .26), .09, .025), seg=10)

# ---------- 3. furniture, correct scale (human 1.7 m) ----------
def bed_single():
    base_mats(); mat("blanket", "#7c3a34", .95); mat("sheet", "#efe8da", .95)
    for x in (-.92, .92):
        for y in (-.42, .42): B("wood_dark", (x, y, .28), (.09, .09, .56))
    B("wood_dark", (-.95, 0, .75), (.08, .95, 1.1))      # headboard
    B("wood_dark", (.95, 0, .5), (.08, .95, .62))        # footboard
    B("wood", (0, 0, .34), (1.95, .92, .1))
    B("sheet", (0, 0, .47), (1.9, .88, .16))
    B("blanket", (.28, 0, .53), (1.3, .92, .1))
    B("white", (-.68, 0, .58), (.5, .62, .13))           # pillow

def judge_bench():
    base_mats(); mat("leather", "#5d3a28", .8)
    B("wood_dark", (0, 0, .55), (.85, 2.6, 1.1))
    B("wood", (0, 0, 1.14), (1.0, 2.8, .09))
    for y in (-.85, 0, .85): B("wood", (.44, y, .58), (.05, .68, .8))   # front panels
    B("gold", (.47, 0, .72), (.03, .3, .3))                              # crest plate
    B("leather", (-.75, 0, .5), (.5, .55, .09))                          # judge chair seat
    B("leather", (-1.0, 0, .95), (.09, .55, .95))
    for x in (-.95, -.55):
        for y in (-.22, .22): B("wood_dark", (x, y, .25), (.07, .07, .5))
    C("wood_dark", (.1, -.7, 1.24), (0, 1, 0), .045, .3)                 # gavel handle
    C("wood", (.1, -.52, 1.24), (0, 1, 0), .07, .14)                     # gavel head
    B("white", (0, .55, 1.2), (.34, .45, .025))                          # papers

def long_table():
    base_mats()
    B("wood", (0, 0, .74), (2.6, 1.0, .08))
    B("wood_dark", (0, 0, .64), (2.35, .82, .1))
    for x in (-1.15, 1.15):
        for y in (-.38, .38): B("wood_dark", (x, y, .35), (.11, .11, .7))
    B("wood_dark", (0, -.38, .18), (2.3, .07, .07)); B("wood_dark", (0, .38, .18), (2.3, .07, .07))

def bookshelf():
    base_mats()
    cols = ["#9c3324", "#33506e", "#3f5c3a", "#a87f2e", "#6e3a5e", "#7c4a2a"]
    for i, c in enumerate(cols): mat("book%d" % i, c, .9)
    B("wood_dark", (-.16, 0, .95), (.05, 1.5, 1.9))
    for y in (-.72, .72): B("wood_dark", (0, y, .95), (.36, .06, 1.9))
    B("wood_dark", (0, 0, 1.93), (.4, 1.56, .07)); B("wood_dark", (0, 0, .06), (.38, 1.5, .12))
    rnd = random.Random(21)
    for sh in range(4):
        z = .16 + sh * .45
        B("wood", (0, 0, z), (.34, 1.42, .045))
        y = -.66
        while y < .58:
            w = rnd.uniform(.045, .085); h = rnd.uniform(.26, .36)
            if rnd.random() < .12: y += .12; continue
            B("book%d" % rnd.randint(0, 5), (.02, y + w / 2, z + .025 + h / 2), (.24, w, h),
              rotx=rnd.choice((0, 0, 0, 7)))
            y += w + .008

def wardrobe():
    base_mats()
    B("wood", (0, 0, 1.0), (.62, 1.5, 2.0))
    B("wood_dark", (0, 0, 2.04), (.7, 1.62, .1))
    B("wood_dark", (0, 0, .07), (.68, 1.58, .14))
    for y in (-.375, .375):
        B("wood_light", (.32, y, 1.05), (.035, .68, 1.72))
        B("wood", (.345, y, 1.32), (.02, .5, 1.0)); B("wood", (.345, y, .5), (.02, .5, .5))
    S("brass", (.37, -.06, 1.05), (.04, .04, .04)); S("brass", (.37, .06, 1.05), (.04, .04, .04))

# ---------- 4. animals (readable silhouettes, X forward) ----------
def _quadruped(body_m, dark_m, body_c, body_s, head_c, head_s, snout, leg_h, leg_r=.05, ears=None, tail=None, jitter=.015):
    S(body_m, body_c, body_s, jitter=jitter)
    S(body_m, head_c, head_s, jitter=jitter)
    if snout: S(dark_m, snout[0], snout[1], jitter=jitter)
    bx, by, bz = body_c; sx, sy = body_s[0] * .68, body_s[1] * .72
    for dx in (-sx, sx):
        for dy in (-sy, sy):
            T(dark_m, [(bx + dx, by + dy, bz - body_s[2] * .5), (bx + dx * 1.05, by + dy, leg_h * .45),
                       (bx + dx * 1.08, by + dy, .03)], leg_r, seg=8)
    if ears:
        for dy in (-ears[1], ears[1]):
            C(body_m, (head_c[0] + ears[2], dy, head_c[2] + head_s[2] * .95), (ears[3], dy * 2.2, 1),
              ears[0], ears[4], seg=8, r2=.008)
    if tail: T(dark_m, tail, .035, seg=8)

def rabbit():
    base_mats(); mat("fur", "#b8a894", .95); mat("fur_light", "#e6dcc8", .95); mat("pink", "#d99a9a", .8)
    S("fur", (0, 0, .24), (.3, .2, .22), jitter=.02)                       # body
    S("fur", (.3, 0, .36), (.15, .13, .14), jitter=.015)                   # head
    S("fur_light", (.42, 0, .31), (.08, .08, .07))                         # muzzle
    S("pink", (.5, 0, .34), (.025, .03, .025))                             # nose
    for dy in (-.07, .07):                                                 # long ears, one flopped
        tilt = 1 if dy > 0 else .25
        T("fur", [(.26, dy, .47), (.2, dy * 1.5, .68), (.16 - .18 * (1 - tilt), dy * 1.7, .82 if tilt == 1 else .6)], .045, seg=8)
        T("pink", [(.27, dy, .47), (.21, dy * 1.5, .66)], .022, seg=6)
    for dy in (-.14, .14):                                                 # big hind feet + front paws
        S("fur", (-.18, dy, .07), (.24, .075, .07), jitter=.01)
        T("fur", [(.22, dy * .7, .2), (.3, dy * .7, .03)], .04, seg=8)
    S("fur_light", (-.32, 0, .3), (.09, .09, .09), jitter=.03)             # cotton tail

def horse():
    base_mats(); mat("coat", "#6e4a30", .9); mat("mane", "#3a2a1c", .95); mat("hoof", "#2c2622", .7)
    _quadruped("coat", "coat", (0, 0, 1.32), (.85, .34, .4), (1.12, 0, 1.78), (.3, .17, .24),
               ((1.42, 0, 1.62), (.2, .13, .15)), 1.0, leg_r=.065,
               ears=(.05, .09, -.18, -.2, .22),
               tail=[(-.82, 0, 1.5), (-1.0, 0, 1.05), (-.95, 0, .55)])
    T("coat", [(.62, 0, 1.42), (.92, 0, 1.66), (1.05, 0, 1.8)], .21, seg=12)      # neck
    for i in range(6):                                                            # mane ridge
        t = i / 5; B("mane", (.58 + t * .5, 0, 1.62 + t * .42), (.16, .05, .34), roty=-38)
    for dx in (-.58, .58):
        for dy in (-.24, .24): C("hoof", (dx * 1.08, dy, .045), (0, 0, 1), .075, .09, seg=10)
    B("red", (-.02, 0, 1.74), (.62, .52, .07))                                    # saddle blanket
    B("mane", (-.02, 0, 1.82), (.44, .34, .1))                                    # saddle

def dog():
    base_mats(); mat("coat", "#a8793f", .95); mat("coat_dark", "#7c5a2e", .95)
    _quadruped("coat", "coat_dark", (0, 0, .52), (.42, .2, .24), (.55, 0, .68), (.17, .14, .15),
               ((.73, 0, .62), (.11, .09, .09)), .42, leg_r=.045,
               tail=[(-.42, 0, .62), (-.6, .06, .78), (-.68, .1, .95)])
    for dy in (-.11, .11): S("coat_dark", (.48, dy, .66), (.07, .035, .15), jitter=.01)  # floppy ears
    torus(bm_for("red"), (.44, 0, .62), (1, 0, -.3), .155, .028, seg=18)               # collar

def cat():
    base_mats(); mat("coat", "#4a4a50", .95); mat("coat_light", "#d8d4cc", .95)
    S("coat", (0, 0, .3), (.3, .16, .18), jitter=.012)
    S("coat", (.36, 0, .44), (.13, .12, .12), jitter=.01)
    S("coat_light", (.46, 0, .39), (.06, .07, .06))
    for dy in (-.075, .075):
        C("coat", (.32, dy, .58), (-.15, dy * 2.4, 1), .05, .13, seg=8, r2=.006)       # pointy ears
    for dx in (-.2, .2):
        for dy in (-.1, .1): T("coat", [(dx, dy, .2), (dx * 1.05, dy, .03)], .035, seg=8)
    T("coat", [(-.3, 0, .36), (-.48, .08, .5), (-.44, .14, .78)], .032, seg=8)         # tail up

def pig():
    base_mats(); mat("skin", "#d99a92", .9); mat("skin_dark", "#c07a72", .9)
    _quadruped("skin", "skin_dark", (0, 0, .52), (.5, .3, .32), (.58, 0, .56), (.22, .2, .2),
               None, .4, leg_r=.055,
               ears=(.07, .13, -.05, -.5, .16),
               tail=[(-.5, 0, .66), (-.62, .05, .78), (-.56, .1, .86)])
    C("skin_dark", (.8, 0, .54), (1, 0, 0), .1, .09, seg=14)                            # snout disc
    for dy in (-.04, .04): S("black", (.85, dy, .54), (.018, .018, .03), seg=8)

def chicken():
    base_mats(); mat("feather", "#e8e2d4", .95); mat("comb", "#c03a2c", .8); mat("beak", "#e0a83c", .7)
    S("feather", (0, 0, .3), (.24, .18, .2), jitter=.025)
    T("feather", [(.16, 0, .38), (.26, 0, .52)], .07, seg=10)
    S("feather", (.3, 0, .56), (.1, .085, .09), jitter=.012)
    C("beak", (.42, 0, .54), (1, 0, -.1), .035, .11, seg=8, r2=.006)
    for dx in (-.03, .03, .09): S("comb", (.3 + dx, 0, .67), (.035, .02, .05), seg=8)
    S("comb", (.38, 0, .45), (.035, .025, .06), seg=8)                                  # wattle
    for i in range(5):                                                                  # tail fan
        a = math.radians(-36 + i * 18)
        T("feather", [(-.2, 0, .4), (-.42, math.sin(a) * .22, .62 + math.cos(a) * .1)], .035, seg=6)
    for dy in (-.08, .08):
        T("beak", [(0, dy, .16), (0, dy, .02)], .018, seg=6)
        for da in (-.5, 0, .5): T("beak", [(0, dy, .02), (.09, dy + da * .07, .01)], .01, seg=5)

def sheep():
    base_mats(); mat("wool", "#ece5d4", .98); mat("face", "#4a4038", .9)
    S("wool", (0, 0, .62), (.48, .34, .36), jitter=.07, seed=31)
    rnd = random.Random(33)
    for _ in range(16):
        a, b = rnd.uniform(0, 6.28), rnd.uniform(-.9, .9)
        S("wool", (math.cos(a) * .42, math.sin(a) * .3, .62 + b * .3), (.15, .15, .15), seg=10, jitter=.04, seed=rnd.randint(0, 999))
    S("face", (.56, 0, .68), (.16, .11, .13), jitter=.01)
    S("wool", (.48, 0, .82), (.13, .13, .09), jitter=.04)
    for dy in (-.14, .14): S("face", (.48, dy, .72), (.05, .09, .035), jitter=.008)
    for dx in (-.3, .3):
        for dy in (-.18, .18): T("face", [(dx, dy, .38), (dx, dy, .03)], .04, seg=8)

def cow():
    base_mats(); mat("hide", "#e6ded0", .92); mat("patch", "#4a3428", .92); mat("pink", "#d99a9a", .85)
    _quadruped("hide", "hide", (0, 0, 1.05), (.78, .38, .44), (1.0, 0, 1.12), (.26, .2, .24),
               ((1.26, 0, .98), (.16, .17, .15)), .8, leg_r=.07,
               tail=[(-.78, 0, 1.28), (-.9, 0, .8), (-.86, 0, .45)])
    for c, s in (((-.3, .3, 1.2), (.34, .14, .3)), ((.35, -.32, 1.05), (.3, .12, .34)), ((-.55, -.28, .95), (.26, .12, .26))):
        S("patch", c, s, jitter=.03)
    for dy in (-.2, .2):                                                                # horns + ears
        T("white", [(.92, dy * .7, 1.34), (.88, dy * 1.5, 1.48), (.95, dy * 1.8, 1.6)], .035, seg=8)
        S("hide", (.9, dy * 1.35, 1.18), (.06, .13, .045), jitter=.01)
    S("pink", (-.55, 0, .52), (.2, .2, .17), jitter=.015)                              # udder

# ---------- 5. crowd ----------
def crowd_silhouettes():
    base_mats()
    tones = ["#3a3f4a", "#4a4038", "#33424e", "#54453a", "#2e3438", "#5e4a3a"]
    for i, c in enumerate(tones): mat("crowd%d" % i, c, .97)
    mat("skin_tone", "#c9a184", .9)
    rnd = random.Random(41)
    for row in range(4):
        x = -row * .85; n = 7 - (row % 2)
        for i in range(n):
            y = -2.4 + i * (4.8 / max(1, n - 1)) + rnd.uniform(-.14, .14)
            h = rnd.uniform(1.5, 1.82); m = "crowd%d" % rnd.randint(0, 5)
            C(m, (x, y, h * .42), (0, 0, 1), .21, h * .84, seg=10, r2=.15)            # coat body
            S("skin_tone", (x, y, h * .93), (.115, .115, .13), seg=12)                 # head
            hat = rnd.random()
            if hat < .4:                                                                # brim hat
                C("black", (x, y, h * 1.0), (0, 0, 1), .19, .03, seg=14)
                C("black", (x, y, h * 1.07), (0, 0, 1), .115, .13, seg=12)
            elif hat < .6:                                                              # cap
                S(m, (x, y, h * 1.0), (.13, .13, .07), seg=12)
            if rnd.random() < .35:                                                      # raised arm
                T(m, [(x, y + .2, h * .72), (x + .1, y + .38, h * 1.02)], .05, seg=7)

# ---------- 6. period props / vehicles / weapons ----------
def musket():
    base_mats()
    prism(bm_for("wood_dark"), [(-.62, .02), (-.5, .16), (-.1, .13), (.45, .1), (.62, .07), (.62, .0), (-.3, -.03), (-.58, -.1)], -.035, .035)
    C("iron", (.28, 0, .135), (1, 0, 0), .026, 1.05, seg=10)                 # barrel
    C("iron", (.83, 0, .135), (1, 0, 0), .032, .05, seg=10)                  # muzzle
    B("iron", (-.16, .05, .17), (.16, .03, .09))                              # lock plate
    T("iron", [(-.2, 0, .17), (-.13, 0, .27), (-.05, 0, .2)], .018, seg=6)   # cock/hammer
    T("brass", [(-.28, 0, -.02), (-.18, 0, -.09), (-.05, 0, -.03)], .014, seg=6)  # trigger guard
    for x in (.05, .42): torus(bm_for("brass"), (x, 0, .1), (1, 0, 0), .05, .012, seg=12, rs=6)
    T("iron", [(.1, .045, .1), (.72, .045, .12)], .008, seg=5)                # ramrod

def cannon():
    base_mats()
    C("iron", (.25, 0, .78), (1, 0, .1), .17, 1.9, seg=18, r2=.13)           # barrel
    C("iron", (1.22, 0, .88), (1, 0, .1), .19, .16, seg=18)                  # muzzle flare
    S("iron", (-.78, 0, .68), (.14, .14, .14))                                # cascabel
    for x in (-.45, .35): torus(bm_for("iron"), (x, 0, .74 + x * .1), (1, 0, .1), .185, .035, seg=18)
    for dy in (-.3, .3):                                                      # cheeks
        prism(bm_for("wood_dark"), [(-.75, .28), (.55, .28), (.35, .72), (-.5, .72)], dy - .06, dy + .06)
    B("wood_dark", (-.95, 0, .3), (1.1, .34, .14), roty=16)                   # trail
    for dy in (-.52, .52):                                                    # big spoked wheels
        torus(bm_for("wood_dark"), (-.05, dy, .55), (0, 1, 0), .52, .055, seg=22)
        torus(bm_for("iron"), (-.05, dy, .55), (0, 1, 0), .56, .025, seg=22)
        C("wood", (-.05, dy, .55), (0, 1, 0), .11, .14, seg=12)
        for i in range(6):
            a = i * math.pi / 3
            T("wood", [(-.05, dy, .55), (-.05 + math.cos(a) * .5, dy, .55 + math.sin(a) * .5)], .032, seg=6)
    S("iron", (-1.35, .42, .17), (.17, .17, .17)); S("iron", (-1.35, -.42, .17), (.17, .17, .17))
    S("iron", (-1.35, 0, .45), (.17, .17, .17))                               # cannonball pile

def sword():
    base_mats(); mat("steel", "#c8ccd2", .25, .9)
    prism(bm_for("steel"), [(.12, -.045), (.95, -.03), (1.12, 0), (.95, .03), (.12, .045)], -.012, .012)
    B("gold", (.08, 0, 0), (.05, .3, .06))                                    # crossguard
    C("wood_dark", (-.06, 0, 0), (1, 0, 0), .032, .24, seg=10)               # grip
    S("gold", (-.21, 0, 0), (.05, .05, .05))                                  # pommel
    B("red", (.02, 0, -.09), (.03, .03, .12))                                 # tassel

def rowboat():
    base_mats()
    prof = [(-1.7, .62), (-1.55, .18), (-.9, -.05), (.9, -.05), (1.6, .3), (1.85, .72), (1.2, .66), (-1.1, .66)]
    prism(bm_for("wood"), prof, -.55, .55)
    B("black", (0, 0, .63), (2.9, .92, .16))                                  # dark hollow interior (inset above hull cap)
    for dy in (-.56, .56): B("wood_dark", (0, dy, .73), (3.3, .09, .09))      # gunwale rails
    B("wood_dark", (-1.62, 0, .73), (.09, 1.15, .09))
    B("wood_dark", (-.2, 0, .7), (.34, 1.0, .06)); B("wood_dark", (.75, 0, .7), (.34, 1.0, .06))  # thwarts
    B("wood_dark", (-1.25, 0, .7), (.4, .95, .06))
    for dy in (-.68, .68):                                                    # oars
        T("wood_light", [(.1, dy * .6, .62), (-.5, dy, .3)], .028, seg=7)
        B("wood_light", (-.62, dy * 1.06, .24), (.34, .13, .03), rotz=0, rotx=18 if dy > 0 else -18)
    C("iron", (1.72, 0, .78), (0, 0, 1), .035, .16, seg=8)                   # bow ring post

def sailing_ship():
    base_mats(); mat("sail", "#efe6d2", .95); mat("hull_red", "#7c3324", .9)
    prof = [(-2.9, 1.15), (-2.6, .25), (-1.4, -.25), (1.6, -.25), (2.7, .45), (3.15, 1.3), (2.2, 1.22), (-2.1, 1.22)]
    prism(bm_for("wood_dark"), prof, -.85, .85)
    prism(bm_for("hull_red"), [(-2.75, .62), (2.85, .78), (2.95, .98), (-2.85, .85)], -.88, .88)  # stripe
    B("wood", (0, 0, 1.26), (5.2, 1.6, .1))                                   # deck
    B("wood_dark", (-2.35, 0, 1.65), (1.15, 1.45, .75))                       # sterncastle
    B("gold", (-2.95, 0, 1.7), (.08, 1.2, .55))                               # stern windows band
    for x, mh, sw in ((-.9, 4.6, 2.5), (1.15, 4.0, 2.1)):                     # masts + square sails
        C("wood_dark", (x, 0, 1.3 + mh / 2), (0, 0, 1), .07, mh, seg=10)
        for i, (zz, ww) in enumerate(((1.3 + mh * .78, sw), (1.3 + mh * .5, sw * 1.12))):
            C("wood_dark", (x, 0, zz + .55), (0, 1, 0), .04, ww + .3, seg=8)
            B("sail", (x - .09, 0, zz), (.05, ww, 1.05))
        B("red", (x + .28, 0, 1.42 + mh), (.55, .03, .2))                     # pennant
    T("wood_dark", [(2.9, 0, 1.25), (3.9, 0, 2.1)], .05, seg=8)               # bowsprit
    prism(bm_for("sail"), [(2.95, 1.35), (3.8, 2.05), (2.95, 2.6)], -.03, .03)  # jib
    for dy in (-.9, .9):                                                      # cannon ports
        for x in (-1.5, -.5, .5, 1.5): B("black", (x, dy, .72), (.3, .05, .3))

def horse_cart():
    base_mats(); mat("canvas", "#d8cbb0", .97)
    B("wood", (-.4, 0, .95), (2.0, 1.35, .1))                                 # bed
    for dy in (-.66, .66): B("wood_dark", (-.4, dy, 1.28), (2.0, .07, .62))   # side rails
    B("wood_dark", (-1.38, 0, 1.28), (.07, 1.35, .62))
    B("wood", (.62, 0, 1.22), (.5, 1.2, .09))                                 # driver bench
    B("wood_dark", (.4, 0, 1.48), (.08, 1.2, .45))
    for dy in (-.78, .78):                                                    # wheels
        torus(bm_for("wood_dark"), (-.55, dy, .62), (0, 1, 0), .6, .06, seg=22)
        C("wood", (-.55, dy, .62), (0, 1, 0), .12, .15, seg=12)
        for i in range(6):
            a = i * math.pi / 3
            T("wood", [(-.55, dy, .62), (-.55 + math.cos(a) * .57, dy, .62 + math.sin(a) * .57)], .035, seg=6)
    for dy in (-.45, .45): T("wood_dark", [(.55, dy, .9), (2.1, dy * .8, .95)], .04, seg=8)  # shafts
    # cargo: sacks + barrels
    S("canvas", (-.95, -.3, 1.28), (.42, .34, .3), jitter=.03); S("canvas", (-.9, .32, 1.25), (.4, .32, .28), jitter=.03)
    C("wood", (-.15, .3, 1.32), (0, 0, 1), .27, .68, seg=14, r2=.24)
    torus(bm_for("iron"), (-.15, .3, 1.32), (0, 0, 1), .275, .02, seg=18)

def locomotive():
    base_mats(); mat("boiler", "#2c3438", .45, .6); mat("cab_red", "#7c2f24", .8)
    B("iron", (0, 0, .62), (4.4, 1.5, .18))                                   # frame
    C("boiler", (.85, 0, 1.28), (1, 0, 0), .52, 2.3, seg=20)                  # boiler
    C("iron", (2.02, 0, 1.28), (1, 0, 0), .54, .1, seg=20)                    # smokebox door
    C("iron", (1.75, 0, 2.05), (0, 0, 1), .13, .62, seg=12, r2=.24)           # chimney flare
    S("brass", (.95, 0, 1.88), (.24, .24, .2))                                # steam dome
    C("brass", (.35, 0, 1.95), (0, 0, 1), .07, .34, seg=10)                   # whistle/safety
    B("cab_red", (-1.35, 0, 1.5), (1.35, 1.55, 1.75))                         # cab
    B("iron", (-1.35, 0, 2.48), (1.6, 1.8, .12))                              # cab roof
    for dy in (-.79, .79): B("black", (-1.2, dy, 1.85), (.62, .04, .62))      # cab windows
    prism(bm_for("cab_red"), [(2.05, .25), (2.75, .08), (2.05, .72)], -.72, .72)  # cowcatcher
    C("brass", (2.15, 0, 1.95), (1, 0, 0), .17, .24, seg=14)                  # headlamp
    mat("lampglass", "#ffd98f", .3); emit("lampglass", "#ffc45e", 2.0)
    C("lampglass", (2.29, 0, 1.95), (1, 0, 0), .13, .04, seg=14)
    for x, r in ((-1.45, .52), (-.35, .52), (1.05, .34), (1.75, .34)):        # wheels
        for dy in (-.68, .68):
            C("cab_red", (x, dy, r), (0, 1, 0), r, .12, seg=20)
            C("iron", (x, dy * 1.06, r), (0, 1, 0), r * .32, .06, seg=12)
    T("iron", [(-1.45, .8, .52), (-.35, .8, .52)], .045, seg=8)               # coupling rod

def hot_air_balloon():
    base_mats(); mat("balloon_red", "#b03a2c", .85); mat("balloon_cream", "#efe0c2", .85)
    # striped envelope: sphere with gore bands by longitude
    t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=24, v_segments=18, radius=1.0)
    bands = {}
    for v in t.verts:
        v.co = Vector((v.co.x * 1.55, v.co.y * 1.55, v.co.z * 1.75)) + Vector((0, 0, 3.6))
    for f in t.faces:
        c = sum((v.co for v in f.verts), Vector()) / len(f.verts)
        ang = math.degrees(math.atan2(c.y, c.x)) % 360
        bands.setdefault("balloon_red" if int(ang // 30) % 2 else "balloon_cream", []).append(f)
    for m, faces in bands.items():
        bm = bm_for(m); vm = {}
        for f in faces:
            vs = []
            for v in f.verts:
                key = tuple(round(k, 4) for k in v.co)
                if key not in vm: vm[key] = bm.verts.new(v.co)
                vs.append(vm[key])
            try: bm.faces.new(vs)
            except ValueError: pass
    t.free()
    C("balloon_red", (0, 0, 1.98), (0, 0, 1), .34, .5, seg=16, r2=.62)        # throat
    for sx in (-1, 1):
        for sy in (-1, 1):
            T("wood_dark", [(sx * .42, sy * .42, 1.05), (sx * .3, sy * .3, 1.85)], .022, seg=6)
    B("wood", (0, 0, .62), (.95, .95, .85))                                   # basket
    B("wood_dark", (0, 0, 1.07), (1.02, 1.02, .09))
    for i in range(4): B("wood_dark", (0, -.36 + i * .24, .62), (.98, .05, .8))
    for sx in (-.62, .62): S("canvas_bag", (sx, 0, .55), (.17, .2, .26), jitter=.02) if False else None
    mat("sandbag", "#b39b72", .97)
    for sx in (-.6, .6): S("sandbag", (sx, 0, .52), (.16, .2, .27), jitter=.02)

def guillotine():
    base_mats(); mat("steel", "#c8ccd2", .25, .9)
    for dy in (-.55, .55): B("wood_dark", (0, dy, 1.9), (.16, .16, 3.8))      # uprights
    B("wood_dark", (0, 0, 3.86), (.2, 1.35, .18))                             # crossbeam
    prism_yz(bm_for("steel"), [(-.5, 3.55), (.5, 3.55), (.5, 3.05), (-.5, 2.72)], -.035, .035)  # angled blade
    B("wood", (0, 0, .78), (1.9, .62, .1))                                    # bench
    for x in (-.8, .8):
        for dy in (-.24, .24): B("wood_dark", (x, dy, .38), (.1, .1, .76))
    B("wood_dark", (.28, 0, .95), (.1, .66, .3))                              # lunette board
    C("black", (.28, 0, .98), (1, 0, 0), .13, .12, seg=14)
    T("wood_dark", [(0, .55, 3.8), (.9, .9, 1.2)], .02, seg=6)                # rope
    B("wood", (-1.05, 0, .3), (.62, .8, .6))                                  # basket (empty, lid ajar)
    B("wood_dark", (-1.05, .18, .66), (.62, .5, .06), rotx=14)
    B("wood_dark", (0, 0, .09), (2.3, 1.5, .18))                              # platform

def printing_press():
    base_mats(); mat("paper", "#f4efe2", .95)
    for x in (-.55, .55):
        for dy in (-.5, .5): B("wood_dark", (x, dy, .85), (.14, .14, 1.7))
    B("wood_dark", (0, 0, 1.78), (1.35, 1.2, .16))                            # top beam
    B("wood", (0, 0, .62), (1.7, 1.05, .1))                                   # bed
    B("iron", (-.25, 0, .72), (.85, .8, .07))                                 # type forme
    for i in range(5): B("black", (-.25, -.3 + i * .15, .765), (.7, .07, .015))  # type rows
    C("wood_dark", (0, 0, 1.35), (0, 0, 1), .11, .75, seg=12)                 # screw
    B("iron", (0, 0, .95), (.7, .75, .09))                                    # platen
    T("wood_dark", [(0, 0, 1.62), (1.15, .55, 1.35)], .045, seg=8)            # pull bar
    S("wood", (1.18, .57, 1.34), (.07, .07, .07))
    B("paper", (.62, 0, .7), (.55, .72, .02), roty=-7)                        # sheet
    C("wood", (.95, -.42, .32), (0, 0, 1), .3, .64, seg=14, r2=.27)           # paper roll barrel

def telegraph():
    base_mats(); mat("paper", "#f4efe2", .95)
    B("wood", (0, 0, .72), (1.15, .7, .07))                                   # desk top
    for x in (-.5, .5):
        for dy in (-.28, .28): B("wood_dark", (x, dy, .36), (.08, .08, .72))
    B("wood_dark", (-.28, -.12, .8), (.52, .4, .09))                          # key base
    T("brass", [(-.48, -.12, .88), (-.12, -.12, .9)], .025, seg=8)            # lever
    C("wood_dark", (-.1, -.12, .93), (0, 0, 1), .055, .05, seg=12)            # knob
    C("brass", (-.45, -.12, .86), (0, 0, 1), .035, .07, seg=10)
    for dy in (.16, .34):                                                     # sounder coils
        C("red", (.32, dy - .1, .92), (0, 0, 1), .075, .3, seg=12)
        C("wood_dark", (.32, dy - .1, 1.09), (0, 0, 1), .09, .04, seg=12)
    B("wood_dark", (.32, .15, .79), (.3, .42, .06))
    T("black", [(-.28, -.12, .85), (.2, .1, .8), (.32, .2, .85)], .012, seg=6)  # wire
    B("paper", (.05, -.22, .765), (.4, .3, .015), rotz=12)                    # telegram form

def old_camera():
    base_mats(); mat("lens", "#28455e", .12); emit("lens", "#7fb2d9", .5)
    B("wood_dark", (0, 0, 1.28), (.62, .72, .72))                             # box body
    B("black", (.34, 0, 1.28), (.14, .6, .6))                                 # bellows front
    for i in range(3): B("wood_dark", (.3 + i * .05, 0, 1.28), (.025, .64 - i * .04, .64 - i * .04))
    C("brass", (.48, 0, 1.28), (1, 0, 0), .14, .16, seg=16)                   # lens barrel
    C("lens", (.57, 0, 1.28), (1, 0, 0), .105, .03, seg=16)
    B("wood", (-.36, 0, 1.28), (.08, .78, .78))                               # plate back
    for a in (90, 210, 330):                                                  # tripod
        dx, dy = math.cos(math.radians(a)) * .55, math.sin(math.radians(a)) * .55
        T("wood_dark", [(0, 0, .95), (dx, dy, .02)], .04, seg=8)
    S("iron", (0, 0, .95), (.09, .09, .09))
    B("black", (-.15, 0, 1.72), (.4, .5, .05), roty=18)                       # focusing hood flap

def oil_lamp():
    base_mats(); mat("flame", "#ffb84d", .5); emit("flame", "#ff9a2e", 3.2)
    mat("lampglass", "#f2e3c2", .15); emit("lampglass", "#ffc45e", 1.1); alpha("lampglass", .55)
    C("brass", (0, 0, .05), (0, 0, 1), .17, .1, seg=18, r2=.13)
    S("brass", (0, 0, .19), (.15, .15, .11))                                  # font
    C("brass", (0, 0, .31), (0, 0, 1), .055, .1, seg=12)                      # burner
    S("flame", (0, 0, .44), (.045, .045, .11), seg=12)
    C("lampglass", (0, 0, .52), (0, 0, 1), .085, .42, seg=16, r2=.055)        # chimney
    torus(bm_for("brass"), (.17, 0, .2), (0, 1, 0), .09, .016, seg=16)        # handle

def pocket_watch():
    base_mats(); mat("face", "#f6f1e2", .6)
    C("gold", (0, 0, .42), (1, 0, 0), .4, .09, seg=28)                        # case (standing, face +X)
    C("face", (.05, 0, .42), (1, 0, 0), .345, .02, seg=28)
    torus(bm_for("gold"), (.055, 0, .42), (1, 0, 0), .36, .028, seg=28)
    for i in range(12):
        a = i * math.pi / 6
        B("black", (.065, math.cos(a) * .29, .42 + math.sin(a) * .29), (.012, .035, .07), rotx=-math.degrees(a) + 90)
    B("black", (.07, .07, .5), (.014, .035, .2), rotx=38)                     # hour hand
    B("black", (.07, -.11, .36), (.014, .028, .27), rotx=-115)                # minute hand
    S("gold", (.075, 0, .42), (.03, .03, .03))
    C("gold", (0, 0, .88), (0, 0, 1), .07, .09, seg=12)                       # crown
    torus(bm_for("gold"), (0, 0, 1.02), (1, 0, 0), .1, .022, seg=18)          # bow ring
    for i in range(5):                                                        # chain links trailing
        torus(bm_for("gold"), (-.05 - i * .13, .1 + i * .1, .95 - i * .16), (1, 0, .4), .075, .016, seg=14)

def treasure_chest():
    base_mats()
    B("wood_dark", (0, 0, .34), (1.15, .72, .68))
    C("wood", (0, 0, .68), (0, 1, 0), .36, .72, seg=18)                       # domed lid
    B("wood_dark", (0, 0, .68), (1.15, .72, .1))
    for y in (-.24, .24):
        B("iron", (0, y, .36), (1.19, .09, .72))
        C("iron", (0, y, .68), (0, 1, 0), .375, .09, seg=18)
    B("iron", (.59, 0, .52), (.05, .2, .3))                                   # lock plate
    S("gold", (.63, 0, .5), (.055, .055, .07))
    for sx in (-1, 1):
        torus(bm_for("iron"), (sx * .6, 0, .42), (1, 0, 0), .11, .022, seg=14)  # side handles
    for i in range(9):                                                        # coins spilling front
        C("gold", (.72 + (i % 3) * .14, -.25 + (i // 3) * .22, .025), (0, 0, 1), .06, .025, seg=12)

def gold_coins():
    base_mats(); mat("sack", "#8a6f4d", .97)
    S("gold", (0, 0, .1), (.75, .75, .3), jitter=.05, seed=51)                # mound
    rnd = random.Random(53)
    for _ in range(60):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, .95)
        x, y = math.cos(a) * r, math.sin(a) * r
        z = max(.02, .38 * (1 - r * r) + rnd.uniform(-.02, .04))
        C("gold", (x, y, z), (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 1), .065, .022, seg=12)
    S("sack", (-.95, .55, .3), (.34, .34, .38), jitter=.03)                   # money sack
    C("sack", (-.95, .55, .68), (0, 0, 1), .13, .16, seg=12, r2=.17)
    torus(bm_for("red"), (-.95, .55, .62), (0, 0, 1), .145, .025, seg=14)
    S("gold", (.85, -.6, .12), (.16, .16, .12), jitter=.02)                   # nugget

def document_scroll():
    base_mats(); mat("paper", "#f0e6cc", .95); mat("ink", "#3a342c", .9); mat("seal", "#a02c22", .6)
    B("paper", (0, 0, .62), (.04, .95, 1.15), roty=-6)                        # sheet, slight tilt
    C("paper", (0, 0, 1.24), (0, 1, 0), .075, .95, seg=14)                   # top roll
    C("paper", (0, 0, .02), (0, 1, 0), .085, .95, seg=14)                    # bottom roll
    for dy in (-.52, .52):
        C("wood_dark", (0, dy, 1.24), (0, 1, 0), .035, .12, seg=10)
        C("wood_dark", (0, dy, .02), (0, 1, 0), .035, .12, seg=10)
    B("ink", (.035, 0, 1.02), (.015, .62, .07))                               # auto-text placeholder: title bar
    for i in range(6):
        B("ink", (.03, 0, .86 - i * .11), (.012, .72 - (i % 3) * .13, .035))  # text lines
    C("seal", (.045, .26, .16), (1, 0, 0), .09, .03, seg=16)                 # wax seal
    B("red", (.03, .26, .05), (.015, .07, .16))                               # ribbon

def signpost():
    base_mats(); mat("ink", "#3a342c", .9)
    C("wood_dark", (0, 0, 1.15), (0, 0, 1), .07, 2.3, seg=10)
    C("wood_dark", (0, 0, 2.36), (0, 0, 1), .11, .12, seg=10, r2=.02)
    S("stone", (0, 0, .06), (.34, .34, .12), jitter=.03)
    for z, ang, ln in ((2.05, 18, 1.25), (1.68, 168, 1.1), (1.32, -32, .95)):
        a = math.radians(ang); cx, cy = math.cos(a) * ln / 2, math.sin(a) * ln / 2
        B("wood", (cx, cy, z), (ln, .05, .3), rotz=ang)
        B("wood", (math.cos(a) * (ln + .1), math.sin(a) * (ln + .1), z), (.26, .05, .3), rotz=ang + 45)
        B("ink", (cx, cy + .032, z), (ln * .62, .012, .09), rotz=ang)         # auto-text placeholder bar

# ---------- 7. hat pack (origin = base centre, place on head top) ----------
def top_hat():
    base_mats(); mat("felt", "#232126", .92)
    C("felt", (0, 0, .015), (0, 0, 1), .21, .03, seg=22)                     # brim
    C("felt", (0, 0, .17), (0, 0, 1), .135, .3, seg=22, r2=.145)             # crown
    C("red", (0, 0, .06), (0, 0, 1), .14, .07, seg=22)                       # band

def crown():
    base_mats(); mat("gem_red", "#b02a30", .25); mat("gem_blue", "#2a4a9e", .25); mat("gem_green", "#2a7d4a", .25)
    C("gold", (0, 0, .07), (0, 0, 1), .16, .14, seg=22, r2=.15)
    torus(bm_for("gold"), (0, 0, .015), (0, 0, 1), .16, .025, seg=22)
    gems = ("gem_red", "gem_blue", "gem_green")
    for i in range(8):
        a = i * math.pi / 4
        C("gold", (math.cos(a) * .145, math.sin(a) * .145, .22), (0, 0, 1), .045, .17, seg=4, r2=.004)
        S(gems[i % 3], (math.cos(a + .39) * .162, math.sin(a + .39) * .162, .07), (.032, .032, .04), seg=10)
    S("gold", (0, 0, .3), (.035, .035, .035))

def papal_mitre():
    base_mats(); mat("mitre", "#f2ead6", .9)
    prism_yz(bm_for("mitre"), [(-.17, 0), (.17, 0), (.15, .3), (0, .52), (-.15, .3)], -.11, .11)
    B("gold", (0, 0, .05), (.24, .37, .09))
    B("gold", (.115, 0, .3), (.02, .05, .34)); B("gold", (.115, 0, .36), (.02, .2, .05))  # cross front
    for dy in (-.09, .09):                                                    # lappets
        B("mitre", (-.13, dy, -.16), (.03, .11, .34)); B("gold", (-.13, dy, -.31), (.035, .11, .05))

def soldier_helmet():
    base_mats(); mat("steel_green", "#4a5548", .55, .35)
    S("steel_green", (0, 0, .02), (.17, .185, .15), seg=20)
    C("steel_green", (0, 0, -.015), (0, 0, 1), .215, .035, seg=22)           # brim disc
    B("cloth_green", (0, 0, .045), (.3, .05, .045))                           # camo band hint

def tricorn_hat():
    base_mats(); mat("felt", "#2c2622", .92)
    S("felt", (0, 0, .05), (.15, .15, .11), seg=18)                           # crown
    for i in range(3):                                                        # three cocked brim flaps
        a = math.radians(90 + i * 120)
        B("felt", (math.cos(a) * .16, math.sin(a) * .16, .1), (.22, .3, .025),
          rotz=math.degrees(a), roty=-32)
    C("felt", (0, 0, .02), (0, 0, 1), .23, .025, seg=22)
    S("gold", (.16, .1, .09), (.035, .035, .02), seg=10)                      # cockade

def bonnet():
    base_mats(); mat("straw", "#d9b878", .95); mat("ribbon", "#7c9ec4", .9)
    S("straw", (-.02, 0, .05), (.16, .17, .15), seg=18)
    C("straw", (.08, 0, .12), (.55, 0, 1), .235, .025, seg=22)                # front brim
    torus(bm_for("ribbon"), (-.02, 0, .03), (0, 0, 1), .165, .03, seg=20)
    for dy in (-.13, .13): B("ribbon", (.05, dy, -.14), (.04, .07, .3), rotx=10 if dy > 0 else -10)

def judge_wig():
    base_mats(); mat("wig", "#e8e2d2", .97)
    S("wig", (0, 0, .06), (.16, .17, .15), jitter=.03)
    for dy in (-.16, .16):                                                    # side curls columns
        for i in range(4):
            S("wig", (-.02, dy, -.02 - i * .11), (.085, .075, .075), seg=12, jitter=.02, seed=i * 7 + (1 if dy > 0 else 2))
    B("wig", (-.14, 0, -.18), (.07, .24, .5))                                 # back fall

def sailor_cap():
    base_mats(); mat("cap_white", "#f0ece0", .92)
    C("cap_white", (0, 0, .07), (0, 0, 1), .155, .13, seg=20, r2=.17)
    C("cloth_blue", (0, 0, .015), (0, 0, 1), .16, .035, seg=20)
    B("cloth_blue", (.17, 0, .01), (.14, .2, .02))                            # small peak

# ---------- 8. glow props ----------
def glowing_orb():
    base_mats(); mat("orb", "#9fd8e8", .15); emit("orb", "#6fc4e0", 2.6); alpha("orb", .82)
    mat("orb_core", "#eaf7fb", .3); emit("orb_core", "#cdeefb", 3.5)
    S("orb", (0, 0, .42), (.3, .3, .3), seg=24)
    S("orb_core", (0, 0, .42), (.15, .15, .15), seg=18)
    C("iron", (0, 0, .06), (0, 0, 1), .2, .12, seg=16, r2=.13)               # stand
    for i in range(3):
        a = i * 2.1
        T("brass", [(0, 0, .1), (math.cos(a) * .24, math.sin(a) * .24, .3)], .025, seg=7)

def lantern_glow():
    base_mats(); mat("lampglass", "#ffd98f", .25); emit("lampglass", "#ffb84d", 3.0)
    C("iron", (0, 0, .04), (0, 0, 1), .16, .08, seg=16)
    C("lampglass", (0, 0, .3), (0, 0, 1), .125, .44, seg=16)
    for i in range(4):
        a = math.radians(45 + i * 90)
        B("iron", (math.cos(a) * .145, math.sin(a) * .145, .3), (.035, .035, .52))
    C("iron", (0, 0, .58), (0, 0, 1), .19, .12, seg=16, r2=.07)              # cap
    torus(bm_for("iron"), (0, 0, .72), (0, 1, 0), .11, .018, seg=16)         # handle
    S("lampglass", (0, 0, .3), (.07, .07, .14), seg=12)                      # flame core

def candle_cluster():
    base_mats(); mat("wax", "#f2e6cc", .75); mat("flame", "#ffb84d", .5); emit("flame", "#ff9a2e", 3.2)
    C("brass", (0, 0, .025), (0, 0, 1), .34, .05, seg=20)                    # tray
    rnd = random.Random(61)
    for x, y, h in ((0, 0, .52), (.2, .12, .38), (-.19, .14, .44), (.14, -.18, .3), (-.16, -.15, .34), (.02, .24, .26)):
        C("wax", (x, y, .05 + h / 2), (0, 0, 1), .05, h, seg=12)
        S("wax", (x + .04, y, .05 + h - .07), (.025, .025, .07), seg=8)      # drip
        S("flame", (x, y, .12 + h), (.032, .032, .085), seg=10)
    for _ in range(6):
        a = rnd.uniform(0, 6.28)
        S("wax", (math.cos(a) * .26, math.sin(a) * .26, .06), (.05, .05, .025), seg=8)

# ---------- registry + entry ----------
# id: (group, category, tier, name, description)
ASSETS = {
 "interior_room": ("env", "building", "background", "Modular interior room", "Back+side walls, plank floor, window with light shaft and curtains, door, lit fireplace, picture frame. 6.4x5.2 m, walls 3.4 m. Open toward +X/+Y for camera."),
 "church_interior": ("env", "building", "background", "Church / basilica interior", "Stained-glass arched window, 6 columns, altar with cross and candles, 6 pews. 9x7 m. Open toward +X."),
 "street_townhouse_a": ("env", "building", "background", "Brick townhouse front A (3 floors)", "Red-brick house front with lit windows, door, chimney, pitched roof. Front faces +X."),
 "street_townhouse_b": ("env", "building", "background", "Townhouse front B (2 floors)", "Pale-render house front variant, terracotta roof. Front faces +X."),
 "street_lamp": ("env", "prop", "midground", "Victorian street lamp", "Cast-iron lamp post, glowing lantern head, 4.3 m tall."),
 "cobblestone_ground": ("env", "terrain", "background", "Cobblestone ground", "8x8 m rounded cobble setts in three stone tones."),
 "backdrop_dawn": ("env", "terrain", "background", "Sky backdrop: dawn", "Curved cyclorama bands peach-to-pale-blue with low sun disc, radius 14 m behind -X."),
 "backdrop_dusk": ("env", "terrain", "background", "Sky backdrop: dusk", "Curved cyclorama orange-to-indigo with setting sun disc, radius 14 m behind -X."),
 "backdrop_night": ("env", "terrain", "background", "Sky backdrop: night", "Dark blue cyclorama with stars and moon disc, radius 14 m behind -X."),
 "backdrop_storm": ("env", "terrain", "background", "Sky backdrop: storm", "Grey layered storm cyclorama, radius 14 m behind -X."),
 "ground_dirt": ("env", "terrain", "background", "Ground: dirt", "10x10 m dirt plane with tonal mounds."),
 "ground_grass": ("env", "terrain", "background", "Ground: grass", "10x10 m grass-green plane with tonal mounds."),
 "ground_snow": ("env", "terrain", "background", "Ground: snow", "10x10 m snow plane with soft drifts."),
 "ground_sand": ("env", "terrain", "background", "Ground: sand", "10x10 m sand plane with soft dunes."),
 "ground_woodfloor": ("env", "terrain", "background", "Ground: wooden floor", "10x10 m plank floor."),
 "wave_mesh": ("liquid_furniture", "effect", "hero", "Curling flood wave", "Stylized 3.2 m curling wave with foam crest and flood sheet at base, crest curls toward +X."),
 "liquid_surface": ("liquid_furniture", "effect", "background", "Liquid surface (river/sea)", "10x10 m blue water plane with ripple ridges and foam flecks."),
 "flood_plane": ("liquid_furniture", "effect", "background", "Flood plane (murky, raised)", "9x9 m raised murky flood sheet 0.32 m deep; props placed at z=0 sink into it."),
 "bed_single": ("liquid_furniture", "furniture", "midground", "Single bed", "Wooden bed 1.95 m long, mattress top 0.55 m, red blanket, pillow, head/foot boards."),
 "judge_bench": ("liquid_furniture", "furniture", "midground", "Judge bench + chair", "Court bench 2.6 m wide, top 1.18 m, front panels, crest plate, gavel, papers, judge chair behind."),
 "long_table": ("liquid_furniture", "furniture", "midground", "Long table", "2.6x1.0 m table, top 0.78 m, correct stickman scale."),
 "bookshelf": ("liquid_furniture", "furniture", "background", "Bookshelf with books", "1.5 m wide, 1.95 m tall, 4 shelves of varied coloured books."),
 "wardrobe": ("liquid_furniture", "furniture", "background", "Wardrobe", "Two-door wardrobe 1.5 m wide, 2.1 m tall, brass knobs."),
 "rabbit": ("animals", "character_prop", "hero", "Rabbit", "Sitting rabbit, long ears (one flopped), pink nose, cotton tail. ~0.85 m to ear tip."),
 "horse": ("animals", "character_prop", "hero", "Horse (saddled)", "Brown horse with mane, tail, red saddle blanket and saddle. Head top ~2.0 m."),
 "dog": ("animals", "character_prop", "midground", "Dog", "Tan dog, floppy ears, red collar, tail up. ~0.85 m at head."),
 "cat": ("animals", "character_prop", "midground", "Cat", "Grey cat, pointy ears, tail up. ~0.65 m at ear."),
 "pig": ("animals", "character_prop", "midground", "Pig", "Pink pig with snout disc, ears, curly tail. ~0.85 m."),
 "chicken": ("animals", "character_prop", "midground", "Chicken", "White hen with red comb/wattle, tail fan. ~0.72 m."),
 "sheep": ("animals", "character_prop", "midground", "Sheep", "Woolly sheep, dark face and legs. ~1.0 m."),
 "cow": ("animals", "character_prop", "hero", "Cow", "Patchy cow with horns, ears, udder. Head top ~1.6 m."),
 "crowd_silhouettes": ("crowd_props", "character_prop", "background", "Crowd silhouettes", "4 rows of simple coated figures, varied heights, hats/caps, some raised arms. ~5 m wide."),
 "musket": ("crowd_props", "equipment", "hero", "Musket", "Flintlock musket 1.45 m, wooden stock, lock, ramrod, brass bands. Lies along X, muzzle +X."),
 "cannon": ("crowd_props", "equipment", "hero", "Cannon", "Naval/field cannon on spoked wheels with trail and cannonball pile. Muzzle +X."),
 "sword": ("crowd_props", "equipment", "hero", "Sword", "Steel arming sword, gold crossguard/pommel, red tassel. Blade +X."),
 "rowboat": ("crowd_props", "vehicle", "hero", "Rowboat", "Wooden rowboat 3.7 m with thwarts and two oars. Bow +X."),
 "sailing_ship": ("crowd_props", "vehicle", "hero", "Sailing ship", "Two-mast square-rigged ship, striped hull, sterncastle, pennants, cannon ports. Bow +X, ~7 m with bowsprit."),
 "horse_cart": ("crowd_props", "vehicle", "hero", "Horse cart (cargo)", "Two-wheel cargo cart with driver bench, shafts, sacks and barrel load. Shafts +X."),
 "locomotive": ("crowd_props", "vehicle", "hero", "Steam locomotive", "Early steam loco: boiler, chimney, brass dome, red cab, cowcatcher, headlamp. Front +X."),
 "hot_air_balloon": ("crowd_props", "vehicle", "hero", "Hot-air balloon", "Red/cream striped envelope, wicker basket, sandbags. ~5.4 m tall."),
 "guillotine": ("crowd_props", "prop", "hero", "Guillotine", "Tasteful silhouette: uprights, angled blade raised, bench, lunette, empty basket, platform."),
 "printing_press": ("crowd_props", "machine", "hero", "Printing press", "Wooden common press: frame, screw, platen, type forme with type rows, pull bar, sheet."),
 "telegraph": ("crowd_props", "equipment", "hero", "Telegraph desk set", "Desk with Morse key, sounder coils, wire, telegram form."),
 "old_camera": ("crowd_props", "equipment", "hero", "Old plate camera", "Wooden bellows camera on tripod, brass lens. Lens +X."),
 "oil_lamp": ("crowd_props", "prop", "midground", "Oil lamp", "Brass oil lamp with glass chimney and emissive flame. 0.75 m."),
 "pocket_watch": ("crowd_props", "prop", "hero", "Pocket watch", "Oversized readable gold pocket watch standing face +X, hands, crown, bow, chain."),
 "treasure_chest": ("crowd_props", "prop", "hero", "Treasure chest", "Domed-lid chest, iron bands, lock, side handles, coins spilling front."),
 "gold_coins": ("crowd_props", "prop", "hero", "Gold coin pile + sack", "Coin mound with scattered coins, money sack, nugget."),
 "document_scroll": ("crowd_props", "prop", "hero", "Document scroll (auto-text)", "Upright parchment scroll, title bar + text-line placeholders, wax seal with ribbon. Face +X; swap ink bars for real text in finishing if needed."),
 "signpost": ("crowd_props", "prop", "midground", "Signpost (auto-text)", "Three direction boards with ink placeholder bars for text."),
 "top_hat": ("hats_glow", "prop", "hero", "Top hat", "Black top hat with red band. Origin at base centre; place on head top."),
 "crown": ("hats_glow", "prop", "hero", "Crown", "Gold crown, 8 points, coloured gems. Origin at base centre."),
 "papal_mitre": ("hats_glow", "prop", "hero", "Papal mitre", "White mitre, gold band and cross, lappets behind. Origin at base centre, cross faces +X."),
 "soldier_helmet": ("hats_glow", "prop", "hero", "Soldier helmet", "Steel helmet with brim disc. Origin at base centre."),
 "tricorn_hat": ("hats_glow", "prop", "hero", "Tricorn hat", "Three-cornered felt hat with gold cockade. Origin at base centre."),
 "bonnet": ("hats_glow", "prop", "hero", "Bonnet", "Straw bonnet, blue ribbon and ties, front brim +X. Origin at base centre."),
 "judge_wig": ("hats_glow", "prop", "hero", "Judge wig", "White curled wig with side curl columns and back fall. Origin at base centre."),
 "sailor_cap": ("hats_glow", "prop", "hero", "Sailor cap", "White sailor cap, blue band and peak. Origin at base centre."),
 "glowing_orb": ("hats_glow", "prop", "hero", "Glowing orb", "Emissive blue orb on iron/brass stand."),
 "lantern_glow": ("hats_glow", "prop", "hero", "Glowing lantern", "Caged lantern, emissive amber glass and flame core, carry handle."),
 "candle_cluster": ("hats_glow", "prop", "midground", "Candle cluster", "Six wax candles of varied height on brass tray, emissive flames."),
}

SMOOTH = ("feather", "fur", "coat", "wool", "hide", "skin", "wave", "wave_dark", "water", "flood",
          "orb", "orb_core", "lampglass", "flame", "glass", "steel_green", "felt", "wig", "straw")

def build(asset_id, out_dir):
    reset()
    globals()[asset_id]()
    parent = root(asset_id)
    finish(parent, smooth_mats=tuple(m for m in SMOOTH if m in MATS))
    os.makedirs(out_dir, exist_ok=True)
    export(os.path.join(out_dir, asset_id + ".glb"))

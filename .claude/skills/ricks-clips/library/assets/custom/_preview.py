"""Asset-pack preview renderer (runs INSIDE Blender on GitHub Actions).
Builds each asset's GLB, then renders one Cycles still per asset for the
contact sheet. Usage:
  blender -b --factory-startup --python _preview.py -- <group|all> <out dir>
Writes <out>/<id>.png, <out>/<id>.glb, <out>/stats_<group>.json"""
import bpy, json, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _asset_pack as pack  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
GROUP, OUT = argv[0], argv[1]
os.makedirs(OUT, exist_ok=True)
ids = [i for i, v in pack.ASSETS.items() if GROUP == "all" or v[0] == GROUP]
print("PREVIEW group", GROUP, "assets", len(ids), ids)

def look_at(cam, target):
    d = Vector(target) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def render_still(asset_id, path):
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center, dims = (lo + hi) / 2, hi - lo
    tris = sum(len(p.vertices) - 2 for o in meshes for p in o.data.polygons)
    sc = bpy.context.scene
    # world + sun
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.62, 0.7, 0.8, 1); bg.inputs[1].default_value = 0.55
    sun_d = bpy.data.lights.new("sun", "SUN"); sun_d.energy = 3.2; sun_d.angle = 0.25
    sun = bpy.data.objects.new("sun", sun_d); sc.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(52), math.radians(18), math.radians(-35))
    # ground disc (skip for terrain/backdrop assets: they ARE the ground/sky)
    cat = pack.ASSETS[asset_id][1]
    if cat != "terrain":
        bpy.ops.mesh.primitive_circle_add(radius=max(dims.x, dims.y) * 0.85 + 0.4,
                                          fill_type='NGON', location=(center.x, center.y, min(0.0, lo.z) - 0.01))
        g = bpy.context.active_object
        gm = bpy.data.materials.new("ground"); gm.use_nodes = True
        gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.32, 0.3, 0.27, 1)
        g.data.materials.append(gm)
    cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d)
    sc.collection.objects.link(cam); sc.camera = cam
    if asset_id.startswith("backdrop_"):
        cam.location = (7.5, 0, 3.2); look_at(cam, (-14, 0, 4.2)); cam_d.lens = 28
    elif cat == "terrain":
        r = max(dims.x, dims.y)
        cam.location = center + Vector((r * 0.75, -r * 0.75, r * 0.85)); look_at(cam, center); cam_d.lens = 35
    else:
        r = max(dims.x, dims.y, dims.z)
        dist = r * 2.1 + 0.6
        cam.location = center + Vector((dist * 0.72, -dist * 0.72, dist * 0.42))
        look_at(cam, center + Vector((0, 0, dims.z * 0.05))); cam_d.lens = 42
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 24; sc.cycles.use_denoising = True
    sc.cycles.device = "CPU"
    sc.render.resolution_x, sc.render.resolution_y = 400, 500
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return {"id": asset_id, "tris": tris,
            "dims_m": [round(float(d), 2) for d in dims],
            "png": os.path.basename(path)}

stats = []
for aid in ids:
    try:
        pack.build(aid, OUT)                      # writes GLB, scene holds the asset
        glb = os.path.join(OUT, aid + ".glb")
        with open(glb, "rb") as f: magic = f.read(4)
        assert magic == b"glTF", "bad GLB magic"
        st = render_still(aid, os.path.join(OUT, aid + ".png"))
        st["glb_bytes"] = os.path.getsize(glb); st["ok"] = True
    except Exception as e:
        import traceback; traceback.print_exc()
        st = {"id": aid, "ok": False, "error": str(e)[:300]}
    print("PREVIEW_RESULT", json.dumps(st))
    stats.append(st)
json.dump(stats, open(os.path.join(OUT, "stats_%s.json" % GROUP), "w"), indent=1)
bad = [s["id"] for s in stats if not s["ok"]]
print("PREVIEW_DONE group=%s ok=%d bad=%s" % (GROUP, len(stats) - len(bad), bad))
if bad: sys.exit(2)

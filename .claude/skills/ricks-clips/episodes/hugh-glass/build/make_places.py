"""Generate episodes/hugh-glass/places/*/place.json from mary-celeste templates.
Only registered Blender assets; scalar scale; fx dust_burst+haze.
Spans: prairie [0,366], camp [367,525], trail [526,793], river [794,1102]."""
import json, os, re, shutil
SRC = '/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(os.path.dirname(HERE), 'places')
EP = 'episodes/hugh-glass'
W = json.load(open('/home/hatch/workspace/tales-in-sticks/ep-hughglass/words.json'))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
DAY = {"preset": "day", "key_dir": [0.62, -0.55, 0.56], "view_transform": "Khronos PBR Neutral",
       "exposure": 0.233, "white_balance": 8037.6}
def haze(color, density=0.004):
    return {"type": "haze", "name": "day_haze", "center": [0, 0, 10],
            "size": [200, 200, 20], "color": color, "density": density}
def dust(name, at, frame, color=(0.9, 0.85, 0.75), count=16, radius=2.6, height=0.8, seed=5):
    return {"type": "dust_burst", "name": name, "at": at, "frame": frame,
            "count": count, "radius": radius, "height": height,
            "color": list(color), "seed": seed}
def base(src_place, place_id, frames):
    d = json.load(open(os.path.join(SRC, src_place, 'place.json')))
    d['place_id'] = place_id; d['episode'] = EP; d['frames'] = frames
    d['camera'] = {'frames': frames}
    return d

# --- prairie (from shore): Glass wakes alone after the grizzly attack
d = base('shore', 'prairie', [0, 366])
d['palette'] = {"stone": "#a98f56", "stone_dark": "#7d683c"}
d['light'] = dict(DAY)
d['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 11,
                "material": {"name": "stone", "color": "#a98f56"}}
d['assets'] = [
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "island_tree_02", "name": "tree_1", "at": [8, 20, 0], "rot": 47, "scale": 3.4},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "tree_stump_01", "name": "stump", "at": [4.5, 5.5, 0]},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "rock064", "name": "rock_1", "at": [10, -8, 0], "scale": 1.0},
    {"asset": "shrub_04", "name": "shrub_0", "at": [-12.5, 9.5, 0]},
    {"asset": "shrub_03", "name": "shrub_1", "at": [6.5, 9.0, 0]},
    {"asset": "grass_medium_02", "name": "grass_0", "at": [-3, 3, 0]},
    {"asset": "fern_02", "name": "fern_0", "at": [3, 4, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [0, 4, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [6, 8, 0], "rot": 30},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
]
d['fx'] = [dust("prairie_dust", [0.0, 1.2, 0], fr('grizzly', 1), color=(0.95, 0.88, 0.72)), haze([0.88, 0.86, 0.78])]
d['characters'] = {"lock": "out/proto_prairie/lock", "who": ["spy", "farmer", "waitress", "carrier_short", "carrier_stocky"], "self_lit": 0.55}
d.pop('strips', None)

# --- camp (from shore): companions take the rifle and leave
v = base('shore', 'camp', [367, 525])
v['palette'] = {"stone": "#8a7a52", "stone_dark": "#65583a"}
v['light'] = dict(DAY)
v['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 13,
                "material": {"name": "stone", "color": "#8a7a52"}}
v['assets'] = [
    {"asset": "garden_shed", "name": "shelter", "at": [0, 14, 0], "rot": 0, "scale": 1.2},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [12, 16, 0], "rot": 30, "scale": 1.2},
    {"asset": "woodentable_01", "name": "table", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "barrel_stove", "name": "stove", "at": [-4.5, 6.5, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [0, 4, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [6, 8, 0], "rot": 30},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_axe", "name": "axe", "at": [-2.2, 3.0, 0], "rot": 15},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
]
v['fx'] = [dust("camp_dust", [0.0, 1.2, 0], fr('rifle', 1)), haze([0.86, 0.83, 0.74])]
v['characters'] = {"lock": "out/proto_camp/lock",
                   "who": ["sergeant", "boy", "farmer", "carrier_short", "carrier_stocky", "spy"], "self_lit": 0.55}
v.pop('strips', None)

# --- trail (from shore): crawling south toward Thunder Butte
g = base('shore', 'trail', [526, 793])
g['palette'] = {"stone": "#9a8a5c", "stone_dark": "#6f6242"}
g['light'] = dict(DAY)
g['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 17,
                "material": {"name": "stone", "color": "#9a8a5c"}}
g['assets'] = [
    {"asset": "boulder_01", "name": "butte_rock", "at": [0, 18, 0], "scale": 2.2},
    {"asset": "rock064", "name": "rock_1", "at": [-9, 10, 0], "scale": 1.2},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "island_tree_02", "name": "tree_1", "at": [10, 20, 0], "rot": 47, "scale": 3.4},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "tree_stump_01", "name": "stump", "at": [4.5, 5.5, 0]},
    {"asset": "shrub_04", "name": "shrub_0", "at": [-12.5, 9.5, 0]},
    {"asset": "shrub_03", "name": "shrub_1", "at": [6.5, 9.0, 0]},
    {"asset": "grass_medium_02", "name": "grass_0", "at": [-3, 3, 0]},
    {"asset": "dandelion_01", "name": "dandelion_0", "at": [2.2, 3.4, 0]},
    {"asset": "nettle_plant", "name": "nettle_0", "at": [-2.4, 4.4, 0]},
    {"asset": "fern_02", "name": "fern_0", "at": [3, 4, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [0, 4, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
]
g['fx'] = [dust("trail_dust", [0.0, 1.2, 0], fr('thunder', 1), color=(0.9, 0.84, 0.7), seed=9),
           haze([0.87, 0.85, 0.76], density=0.004)]
g['characters'] = {"lock": "out/proto_trail/lock",
                   "who": ["spy", "lou", "carrier_tall", "carrier_stocky"], "self_lit": 0.55}
g.pop('strips', None)

# --- river (from shore): raft downstream, Fort Kiowa, forgiveness
c = base('shore', 'river', [794, 1102])
c['palette'] = {"stone": "#8f9464", "stone_dark": "#666c46"}
c['light'] = dict(DAY)
c['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 19,
                "material": {"name": "stone", "color": "#8f9464"}}
c['assets'] = [
    {"asset": "normandy_farmhouse", "name": "fort_house", "at": [0, 14, 0], "rot": 0, "scale": 1.0},
    {"asset": "garden_shed", "name": "shed", "at": [-8, 12, 0], "rot": 10, "scale": 1.0},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [14, 16, 0], "rot": 30, "scale": 1.2},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "water_trough", "name": "trough", "at": [3.4, 3.2, 0], "rot": 10},
    {"asset": "stone_well", "name": "well", "at": [-4.5, 7.5, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [0, 4, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [-5, 7, 0], "rot": 30},
    {"asset": "painted_wooden_bench", "name": "bench", "at": [6, 8, 0], "rot": 45},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_ladder", "name": "ladder", "at": [5.5, 10, 0], "rot": -15},
]
c['fx'] = [dust("river_dust", [0.0, 1.2, 0], fr('reaches', 1)), haze([0.84, 0.86, 0.8], density=0.004)]
c['characters'] = {"lock": "out/proto_river/lock",
                   "who": ["spy", "interpreter", "lou", "carrier_tall", "carrier_stocky", "waitress", "sergeant", "boy"], "self_lit": 0.55}
c.pop('strips', None)

# remove copied mincemeat place dirs
for old in ('beach', 'office', 'berlin', 'sicily'):
    shutil.rmtree(os.path.join(DST, old), ignore_errors=True)
for place, dd in (('prairie', d), ('camp', v), ('trail', g), ('river', c)):
    os.makedirs(os.path.join(DST, place), exist_ok=True)
    with open(os.path.join(DST, place, 'place.json'), 'w') as f:
        json.dump(dd, f, indent=1, ensure_ascii=False)
    print(place, 'frames', dd['frames'], 'assets', len(dd['assets']),
          'fx', [x['type'] for x in dd['fx']], 'who', dd['characters']['who'])

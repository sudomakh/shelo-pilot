"""Generate staged episodes/sodder/places/*/place.json from mary-celeste
templates (shore for the beach, deck for the interiors).
Only registered Blender assets are used; asset scale is scalar; fx types are
dust_burst + haze only. Spans come from make_film.py output:
house [0,440], yard [441,700], ashes [701,1186], billboard [1187,1437].
Paths are absolute (same convention as the tarrare generator); when this
episode folder is copied into the gh-pilot repo the script runs unchanged.
"""
import json, os, re
SRC = '/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(os.path.dirname(HERE), 'places')
EP = 'episodes/sodder'
W = json.load(open('/home/hatch/workspace/tales-in-sticks/ep-sodder/words.json'))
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
    d['place_id'] = place_id
    d['episode'] = EP
    d['frames'] = frames
    d['camera'] = {'frames': frames}
    return d


# --- house (from shore): Christmas Eve at the Sodder house
d = base('shore', 'house', [0, 440])
d['palette'] = {"stone": "#c2a878", "stone_dark": "#a8895e"}
d['light'] = dict(DAY)
d['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 5,
                "material": {"name": "stone", "color": "#c2a878"}}
d['assets'] = [
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 14, 0], "rot": 0, "scale": 1.0},
    {"asset": "wooden_ladder", "name": "ladder", "at": [3, 6, 0], "rot": 20},
    {"asset": "coast_land_rocks_01", "name": "rocks_0", "at": [-8, -6, 0], "scale": 1.0},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "rock064", "name": "rock_1", "at": [10, -8, 0], "scale": 1.0},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "island_tree_02", "name": "tree_1", "at": [8, 20, 0], "rot": 47, "scale": 3.4},
    {"asset": "shrub_04", "name": "shrub_0", "at": [-12.5, 9.5, 0]},
    {"asset": "shrub_03", "name": "shrub_1", "at": [10, 12, 0]},
    {"asset": "fern_02", "name": "fern_0", "at": [-6, 8, 0]},
    {"asset": "grass_medium_02", "name": "grass_0", "at": [4, 8, 0]},
    {"asset": "dandelion_01", "name": "flowers", "at": [-4, -2, 0]},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "tree_stump_01", "name": "stump", "at": [-11.6, 11.4, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "painted_wooden_bench", "name": "bench", "at": [6, 8, 0], "rot": 45},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-1.8, 2.6, 0]},
    {"asset": "wine_barrel_01", "name": "wine_0", "at": [-4.5, 6.5, 0]},
]
d['fx'] = [
    dust("burns_dust", [0.0, 1.2, 0], fr('burns', 1)),
    haze([0.88, 0.84, 0.72]),
]
d['characters'] = {"lock": "out/proto_house/lock",
                   "who": ["farmer", "waitress", "boy", "carrier_short", "lou"], "self_lit": 0.55}
d.pop('strips', None)

# --- yard (from deck): the escape — ladder gone, trucks dead, phone cut
v = base('deck', 'yard', [441, 700])
v['palette'] = {"stone": "#7a7268", "stone_dark": "#5c564e"}
v['light'] = dict(DAY)
v['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#7a7268"}}
v['assets'] = [
    {"asset": "farm_cart", "name": "truck_cart", "at": [-4, 6, 0], "rot": 30},
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 16, 0], "rot": 0, "scale": 1.0},
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "woodenchair_01", "name": "chair_1", "at": [1.5, 1.0, 0], "rot": -20},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_ladder", "name": "ladder", "at": [3, 1, 0], "rot": 20},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
]
v['scatter'] = []
v['fx'] = [dust("ladder_dust", [0.0, 1.2, 0], fr('ladder', 1)), haze([0.85, 0.82, 0.75])]
v['characters'] = {"lock": "out/proto_yard/lock",
                   "who": ["farmer", "waitress", "boy", "carrier_short", "carrier_tall"], "self_lit": 0.55}
v.pop('strips', None)

# --- ashes (from deck): firefighters, no bones, the warning, vertebrae
g = base('deck', 'ashes', [701, 1186])
g['palette'] = {"stone": "#8a6f4d", "stone_dark": "#6e5638"}
g['light'] = dict(DAY)
g['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#8a6f4d"}}
g['assets'] = [
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wine_barrel_01", "name": "wine_0", "at": [-4.5, 6.5, 0]},
    {"asset": "wooden_ladder", "name": "ladder", "at": [3, 1, 0], "rot": 20},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
]
g['scatter'] = []
g['fx'] = [
    dust("bones_dust", [0.0, 4.0, 0], fr('bones', 1), color=(0.7, 0.65, 0.55), count=16, radius=2.0, height=1.0, seed=9),
    haze([0.7, 0.72, 0.68], density=0.004),
]
g['characters'] = {"lock": "out/proto_ashes/lock",
                   "who": ["sergeant", "farmer", "interpreter", "spy", "lou"], "self_lit": 0.55}
g.pop('strips', None)

# --- billboard (from deck): five faces for decades, then the photo
c = base('deck', 'billboard', [1187, 1437])
c['palette'] = {"stone": "#3a4a5a", "stone_dark": "#2c3844"}
c['light'] = dict(DAY)
c['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#3a4a5a"}}
c['assets'] = [
    {"asset": "painted_wooden_bench", "name": "bench", "at": [0, 8, 0], "rot": 0},
    {"asset": "wooden_ladder", "name": "billboard_ladder", "at": [-3, 8, 0], "rot": 0},
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "barrel_stove", "name": "stove", "at": [-4.5, 6.5, 0]},
    {"asset": "metal_jerrycan", "name": "jerry", "at": [4.5, 1.0, 0]},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
]
c['scatter'] = []
c['fx'] = [
    dust("photo_dust", [0.0, 1.2, 0], fr('photo', 1)),
    haze([0.55, 0.6, 0.68], density=0.005),
]
c['characters'] = {"lock": "out/proto_billboard/lock",
                   "who": ["farmer", "waitress", "boy", "carrier_short", "spy"], "self_lit": 0.55}
c.pop('strips', None)

for place, dd in (('house', d), ('yard', v), ('ashes', g), ('billboard', c)):
    os.makedirs(os.path.join(DST, place), exist_ok=True)
    with open(os.path.join(DST, place, 'place.json'), 'w') as f:
        json.dump(dd, f, indent=1, ensure_ascii=False)
    print(place, 'frames', dd['frames'], 'assets', len(dd['assets']),
          'fx', [x['type'] for x in dd['fx']], 'who', dd['characters']['who'])

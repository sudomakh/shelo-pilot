"""Generate staged episodes/mincemeat/places/*/place.json from mary-celeste
templates. Only registered Blender assets; scalar scale; fx dust_burst+haze.
Spans from make_film.py: beach [0,345], office [346,739], berlin [740,966],
sicily [967,1222]."""
import json, os, re
SRC = '/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(os.path.dirname(HERE), 'places')
EP = 'episodes/mincemeat'
W = json.load(open('/home/hatch/workspace/tales-in-sticks/ep-mincemeat/words.json'))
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

# --- beach (from shore): the corpse washes ashore near Huelva
d = base('shore', 'beach', [0, 345])
d['palette'] = {"stone": "#c9b183", "stone_dark": "#a8905f"}
d['light'] = dict(DAY)
d['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 5,
                "material": {"name": "stone", "color": "#c9b183"}}
d['assets'] = [
    {"asset": "garden_shed", "name": "beach_hut", "at": [0, 14, 0], "rot": 0, "scale": 1.2},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "island_tree_02", "name": "tree_1", "at": [8, 20, 0], "rot": 47, "scale": 3.4},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "rock064", "name": "rock_1", "at": [10, -8, 0], "scale": 1.0},
    {"asset": "shrub_04", "name": "shrub_0", "at": [-12.5, 9.5, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [6, 8, 0], "rot": 30},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-1.8, 2.6, 0]},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "painted_wooden_bench", "name": "bench", "at": [6, 8, 0], "rot": 45},
]
d['fx'] = [dust("beach_dust", [0.0, 1.2, 0], fr('fisherman', 1), color=(0.95, 0.92, 0.85)), haze([0.85, 0.88, 0.92])]
d['characters'] = {"lock": "out/proto_beach/lock", "who": ["spy", "farmer", "waitress", "carrier_short"], "self_lit": 0.55}
d.pop('strips', None)

# --- office (from deck): Spanish officials open the briefcase
v = base('deck', 'office', [346, 739])
v['palette'] = {"stone": "#7a7268", "stone_dark": "#5c564e"}
v['light'] = dict(DAY)
v['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#7a7268"}}
v['assets'] = [
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 16, 0], "rot": 0, "scale": 1.0},
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "woodenchair_01", "name": "chair_1", "at": [1.5, 1.0, 0], "rot": -20},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "field_radio", "name": "receiver", "at": [-2.2, 3.2, 0], "rot": 15},
    {"asset": "barrel_stove", "name": "stove", "at": [-4.5, 6.5, 0]},
]
v['scatter'] = []
v['fx'] = [dust("office_dust", [0.0, 1.2, 0], fr('briefcase', 2)), haze([0.85, 0.82, 0.75])]
v['characters'] = {"lock": "out/proto_office/lock",
                   "who": ["sergeant", "boy", "farmer", "carrier_short", "spy"], "self_lit": 0.55}
v.pop('strips', None)

# --- berlin (from deck): German intelligence believes every word
g = base('deck', 'berlin', [740, 966])
g['palette'] = {"stone": "#6a6e72", "stone_dark": "#4e5256"}
g['light'] = dict(DAY)
g['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#6a6e72"}}
g['assets'] = [
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 16, 0], "rot": 0, "scale": 1.0},
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "woodenchair_01", "name": "chair_0", "at": [-1.5, 1.0, 0], "rot": 20},
    {"asset": "woodenchair_01", "name": "chair_1", "at": [1.5, 1.0, 0], "rot": -20},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "field_radio", "name": "receiver", "at": [-2.2, 3.2, 0], "rot": 15},
    {"asset": "morse_key", "name": "morse", "at": [0.8, 2.4, 0], "rot": -10},
    {"asset": "light_table", "name": "map_table", "at": [3.2, 4.5, 0], "rot": 10},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
]
g['scatter'] = []
g['fx'] = [dust("berlin_dust", [0.0, 4.0, 0], fr('berlin', 1), color=(0.7, 0.7, 0.72), count=16, radius=2.0, height=1.0, seed=9),
           haze([0.7, 0.72, 0.75], density=0.004)]
g['characters'] = {"lock": "out/proto_berlin/lock",
                   "who": ["interpreter", "lou", "carrier_tall", "carrier_short", "spy"], "self_lit": 0.55}
g.pop('strips', None)

# --- sicily (from shore): the Allies land almost unopposed
c = base('shore', 'sicily', [967, 1222])
c['palette'] = {"stone": "#b9a77a", "stone_dark": "#8a7a5a"}
c['light'] = dict(DAY)
c['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 5,
                "material": {"name": "stone", "color": "#b9a77a"}}
c['assets'] = [
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 14, 0], "rot": 0, "scale": 1.0},
    {"asset": "inflatable_tank", "name": "tank", "at": [7, 10, 0], "rot": -25, "scale": 1.0},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [3, 5, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [-5, 7, 0], "rot": 30},
    {"asset": "painted_wooden_bench", "name": "bench", "at": [6, 8, 0], "rot": 45},
]
c['fx'] = [dust("sicily_dust", [0.0, 1.2, 0], fr('land', 1)), haze([0.8, 0.82, 0.85], density=0.004)]
c['characters'] = {"lock": "out/proto_sicily/lock",
                   "who": ["lou", "carrier_tall", "farmer", "carrier_short", "spy"], "self_lit": 0.55}
c.pop('strips', None)

for place, dd in (('beach', d), ('office', v), ('berlin', g), ('sicily', c)):
    os.makedirs(os.path.join(DST, place), exist_ok=True)
    with open(os.path.join(DST, place, 'place.json'), 'w') as f:
        json.dump(dd, f, indent=1, ensure_ascii=False)
    print(place, 'frames', dd['frames'], 'assets', len(dd['assets']),
          'fx', [x['type'] for x in dd['fx']], 'who', dd['characters']['who'])

"""Generate staged episodes/wow/places/*/place.json from mary-celeste
templates. Only registered Blender assets; scalar scale; fx dust_burst+haze.
Spans from make_film.py: field [0,373], control [374,678], desk [679,950],
sky [951,1164]."""
import json, os, re
SRC = '/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(os.path.dirname(HERE), 'places')
EP = 'episodes/wow'
W = json.load(open('/home/hatch/workspace/tales-in-sticks/ep-wow/words.json'))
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

# --- snow (from shore): footprints from the forest to the farmhouse
d = base('shore', 'field', [0, 373])
d['palette'] = {"stone": "#b9a77a", "stone_dark": "#8a7a5a"}
d['light'] = dict(DAY)
d['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 5,
                "material": {"name": "stone", "color": "#b9a77a"}}
d['assets'] = [
    {"asset": "garden_shed", "name": "observatory", "at": [0, 14, 0], "rot": 0, "scale": 1.6},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "island_tree_02", "name": "tree_1", "at": [8, 20, 0], "rot": 47, "scale": 3.4},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "dead_tree_trunk", "name": "bare_1", "at": [12, 10, 0], "rot": -20, "scale": 1.1},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "rock064", "name": "rock_1", "at": [10, -8, 0], "scale": 1.0},
    {"asset": "shrub_04", "name": "shrub_0", "at": [-12.5, 9.5, 0]},
    {"asset": "tree_stump_01", "name": "stump", "at": [-11.6, 11.4, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [6, 8, 0], "rot": 30},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-1.8, 2.6, 0]},
    {"asset": "wine_barrel_01", "name": "wine_0", "at": [-4.5, 6.5, 0]},
]
d['fx'] = [dust("wow_dust", [0.0, 1.2, 0], fr('wow', 1), color=(0.95, 0.96, 0.98)), haze([0.85, 0.88, 0.92])]
d['characters'] = {"lock": "out/proto_field/lock", "who": ["boy", "farmer", "waitress", "carrier_short"], "self_lit": 0.55}
d.pop('strips', None)

# --- attic (from deck): footsteps above, newspaper, keys, the maids
v = base('deck', 'control', [374, 678])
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
    {"asset": "wooden_ladder", "name": "ladder", "at": [3, 1, 0], "rot": 20},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "field_radio", "name": "receiver", "at": [-2.2, 3.2, 0], "rot": 15},
    {"asset": "barrel_stove", "name": "stove", "at": [-4.5, 6.5, 0]},
]
v['scatter'] = []
v['fx'] = [dust("signal_dust", [0.0, 1.2, 0], fr('signal', 1)), haze([0.85, 0.82, 0.75])]
v['characters'] = {"lock": "out/proto_control/lock",
                   "who": ["boy", "sergeant", "farmer", "carrier_short", "spy"], "self_lit": 0.55}
v.pop('strips', None)

# --- barn (from deck): four enter one by one; hay, the axe
g = base('deck', 'desk', [679, 950])
g['palette'] = {"stone": "#8a6f4d", "stone_dark": "#6e5638"}
g['light'] = dict(DAY)
g['terrain'] = {"size": [40, 40], "res": 60, "height": 0, "seed": 7,
                "material": {"name": "stone", "color": "#8a6f4d"}}
g['assets'] = [
    {"asset": "garden_shed", "name": "barn_shed", "at": [0, 14, 0], "rot": 0},
    {"asset": "hay_bale", "name": "hay_0", "at": [0, 4, 0]},
    {"asset": "hay_bale", "name": "hay_1", "at": [-3, 5, 0], "rot": 40},
    {"asset": "wooden_axe", "name": "axe", "at": [2.0, 3.0, 0], "rot": 20},
    {"asset": "woodentable_01", "name": "desk", "at": [0, 2, 0]},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "wooden_crate_01", "name": "crate_0", "at": [-3, -1, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "wooden_ladder", "name": "ladder", "at": [3, 1, 0], "rot": 20},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "farm_cart", "name": "cart", "at": [-5, 7, 0], "rot": 30},
]
g['scatter'] = []
g['fx'] = [dust("days_dust", [0.0, 4.0, 0], fr('days', 1), color=(0.7, 0.65, 0.55), count=16, radius=2.0, height=1.0, seed=9),
           haze([0.7, 0.72, 0.68], density=0.004)]
g['characters'] = {"lock": "out/proto_desk/lock",
                   "who": ["interpreter", "boy", "lou", "carrier_tall", "spy"], "self_lit": 0.55}
g.pop('strips', None)

# --- discovery (from shore): smoke, neighbours enter, a century later
c = base('shore', 'sky', [951, 1164])
c['palette'] = {"stone": "#3a4a5a", "stone_dark": "#2c3844"}
c['light'] = dict(DAY)
c['terrain'] = {"size": [240, 240], "res": 120, "height": 2.0, "seed": 5,
                "material": {"name": "stone", "color": "#3a4a5a"}}
c['assets'] = [
    {"asset": "normandy_farmhouse", "name": "house", "at": [0, 14, 0], "rot": 0, "scale": 1.0},
    {"asset": "rail_fence", "name": "fence", "at": [-4, 6, 0], "rot": 15},
    {"asset": "island_tree_02", "name": "tree_0", "at": [-14, 18, 0], "rot": 0, "scale": 3.1},
    {"asset": "dead_tree_trunk", "name": "bare_0", "at": [-16, 14, 0], "rot": 30, "scale": 1.2},
    {"asset": "boulder_01", "name": "rock_0", "at": [-8, -6, 0], "scale": 0.8},
    {"asset": "lantern_01", "name": "lantern", "at": [1.5, 2.5, 0]},
    {"asset": "hay_bale", "name": "hay_0", "at": [3, 5, 0]},
    {"asset": "wooden_crate_02", "name": "crate_1", "at": [3, 1, 0]},
    {"asset": "barrel_01", "name": "barrel", "at": [4.2, 2.2, 0]},
    {"asset": "wooden_bucket_01", "name": "bucket", "at": [2.5, -1.5, 0]},
    {"asset": "wicker_basket_01", "name": "basket", "at": [1.3, 4.2, 0]},
    {"asset": "painted_wooden_bench", "name": "bench", "at": [6, 8, 0], "rot": 45},
]
c['fx'] = [dust("sky_dust", [0.0, 1.2, 0], fr('astronomers', 1)), haze([0.55, 0.6, 0.68], density=0.005)]
c['characters'] = {"lock": "out/proto_sky/lock",
                   "who": ["spy", "boy", "interpreter", "carrier_tall", "lou"], "self_lit": 0.55}
c.pop('strips', None)

for place, dd in (('field', d), ('control', v), ('desk', g), ('sky', c)):
    os.makedirs(os.path.join(DST, place), exist_ok=True)
    with open(os.path.join(DST, place, 'place.json'), 'w') as f:
        json.dump(dd, f, indent=1, ensure_ascii=False)
    print(place, 'frames', dd['frames'], 'assets', len(dd['assets']),
          'fx', [x['type'] for x in dd['fx']], 'who', dd['characters']['who'])

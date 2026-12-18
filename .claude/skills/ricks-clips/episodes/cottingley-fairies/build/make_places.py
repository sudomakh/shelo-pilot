"""Generate episodes/cottingley-fairies/places/*/place.json from mary-celeste templates.
Only registered Blender assets; scalar scale; fx dust_burst+haze.
Spans: stream [0,608], house [609,822], study [823,1043], garden [1044,1266]."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/cottingley-fairies'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-cottingley/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.233,"white_balance":8037.6}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.9,0.85,0.75),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":16,"radius":2.6,"height":0.8,"color":list(color),"seed":seed}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}

# stream: the beck behind the house, wet shoes and the borrowed camera
d=base('stream',[0,608],{"stone":"#7d9a5c","stone_dark":"#57703e"},23)
d['assets']=[A("rail_fence","fence",[-4,6,0],rot=15),A("island_tree_02","tree_0",[-14,18,0],scale=3.1),
 A("island_tree_02","tree_1",[8,20,0],rot=47,scale=3.4),A("tree_stump_01","stump",[4.5,5.5,0]),
 A("boulder_01","rock_0",[-8,-6,0],scale=0.8),A("rock064","rock_1",[10,-8,0]),
 A("shrub_04","shrub_0",[-12.5,9.5,0]),A("shrub_03","shrub_1",[6.5,9.0,0]),
 A("grass_medium_02","grass_0",[-3,3,0]),A("fern_02","fern_0",[3,4,0]),
 A("dandelion_01","dandelion_0",[2.2,3.4,0]),A("nettle_plant","nettle_0",[-2.4,4.4,0]),
 A("water_trough","trough",[3.4,3.2,0],rot=10),A("wicker_basket_01","basket",[1.3,4.2,0]),
 A("wooden_bucket_01","bucket",[2.5,-1.5,0]),A("painted_wooden_bench","bench",[-5,7,0],rot=45)]
d['fx']=[dust("stream_dust",[0.0,1.2,0],fr('plate',1),color=(0.92,0.95,0.82)),haze([0.86,0.9,0.8])]
d['characters']={"lock":"out/proto_stream/lock","who":["grandchild","boy","farmer","waitress","carrier_short","carrier_stocky"],"self_lit":0.55}

# house: Arthur Wright calls them cardboard and bans the camera
v=base('house',[609,822],{"stone":"#9a8a68","stone_dark":"#6f6248"},29)
v['assets']=[A("normandy_farmhouse","house",[0,14,0]),A("garden_shed","shed",[-8,12,0],rot=10),
 A("rail_fence","fence",[-4,6,0],rot=15),A("island_tree_02","tree_0",[12,18,0],scale=3.1),
 A("woodentable_01","table",[0,2,0]),A("woodenchair_01","chair_0",[-1.5,1.0,0],rot=20),
 A("woodenchair_01","chair_1",[1.5,1.0,0],rot=-20),A("lantern_01","lantern",[1.5,2.5,0]),
 A("wooden_crate_01","crate_0",[-3,-1,0]),A("wooden_crate_02","crate_1",[3,1,0]),
 A("barrel_01","barrel",[4.2,2.2,0]),A("barrel_stove","stove",[-4.5,6.5,0]),
 A("wicker_basket_01","basket",[1.3,4.2,0]),A("wooden_bucket_01","bucket",[2.5,-1.5,0]),
 A("vintage_bicycle","bicycle",[6,8,0],rot=30),A("painted_wooden_bench","bench",[-5,7,0],rot=45)]
v['fx']=[dust("house_dust",[0.0,1.2,0],fr('cardboard',1)),haze([0.88,0.85,0.76])]
v['characters']={"lock":"out/proto_house/lock","who":["farmer","grandchild","boy","waitress","carrier_short","carrier_stocky","interpreter"],"self_lit":0.55}

# study: Conan Doyle publishes them as proof; the world believes
g=base('study',[823,1043],{"stone":"#8a7a5e","stone_dark":"#60543e"},31)
g['assets']=[A("normandy_farmhouse","study_house",[0,14,0]),A("garden_shed","shed",[8,12,0],rot=-10),
 A("woodentable_01","table",[0,2,0]),A("woodenchair_01","chair_0",[-1.5,1.0,0],rot=20),
 A("woodenchair_01","chair_1",[1.5,1.0,0],rot=-20),A("lantern_01","lantern",[1.5,2.5,0]),
 A("wooden_crate_01","crate_0",[-3,-1,0]),A("wooden_crate_02","crate_1",[3,1,0]),
 A("barrel_01","barrel",[4.2,2.2,0]),A("wine_barrel_01","wine_barrel",[-4.2,2.2,0]),
 A("wooden_ladder","ladder",[5.5,10,0],rot=-15),A("wicker_basket_01","basket",[1.3,4.2,0]),
 A("painted_wooden_bench","bench",[-5,7,0],rot=45),A("stone_well","well",[-4.5,7.5,0]),
 A("rail_fence","fence",[-4,6,0],rot=15),A("island_tree_02","tree_0",[-14,18,0],scale=3.1)]
g['fx']=[dust("study_dust",[0.0,1.2,0],fr('publishes',1),seed=9),haze([0.86,0.84,0.76])]
g['characters']={"lock":"out/proto_study/lock","who":["interpreter","sergeant","lou","carrier_tall","carrier_stocky","grandchild"],"self_lit":0.55}

# garden: the 1983 admission and the fifth photograph
c=base('garden',[1044,1266],{"stone":"#86a05e","stone_dark":"#5c7440"},37)
c['assets']=[A("normandy_farmhouse","house",[0,14,0]),A("garden_shed","shed",[-8,12,0],rot=10),
 A("rail_fence","fence",[-4,6,0],rot=15),A("island_tree_02","tree_0",[-14,18,0],scale=3.1),
 A("island_tree_02","tree_1",[10,20,0],rot=47,scale=3.4),A("shrub_04","shrub_0",[-12.5,9.5,0]),
 A("shrub_03","shrub_1",[6.5,9.0,0]),A("grass_medium_02","grass_0",[-3,3,0]),
 A("fern_02","fern_0",[3,4,0]),A("dandelion_01","dandelion_0",[2.2,3.4,0]),
 A("stone_well","well",[-4.5,7.5,0]),A("water_trough","trough",[3.4,3.2,0],rot=10),
 A("painted_wooden_bench","bench",[6,8,0],rot=45),A("wicker_basket_01","basket",[1.3,4.2,0]),
 A("wooden_bucket_01","bucket",[2.5,-1.5,0]),A("washing_posts","washing",[-6,9,0],rot=20)]
c['fx']=[dust("garden_dust",[0.0,1.2,0],fr('fifth',1)),haze([0.85,0.89,0.8])]
c['characters']={"lock":"out/proto_garden/lock","who":["spy","old_lou","lou","carrier_tall","carrier_stocky","waitress"],"self_lit":0.55}

for old in ('prairie','camp','trail','river'):
    shutil.rmtree(os.path.join(DST,old),ignore_errors=True)
for place,dd in (('stream',d),('house',v),('study',g),('garden',c)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

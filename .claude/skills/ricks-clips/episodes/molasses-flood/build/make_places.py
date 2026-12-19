"""Generate episodes/molasses-flood/places/*/place.json from mary-celeste templates.
Only registered Blender assets; scalar scale; fx splash/dust_burst/haze.
Spans: street [0,267], tank [268,613], wave [614,950], aftermath [951,1318].
Experiment ep23: backdrop differs from ep20-22 (brown-grey industrial street)."""
import json, os, re
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/molasses-flood'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-molasses/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.233,"white_balance":8037.6}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.85,0.75,0.6),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":20,"radius":3.0,"height":1.0,"color":list(color),"seed":seed}
def splash(name,at,frame):
    return {"type":"splash","name":name,"at":at,"frame":frame,"count":40,"radius":3.5,"height":2.0,"color":[0.35,0.2,0.1],"seed":7}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}

d=base('street',[0,267],{"stone":"#8a7a66","stone_dark":"#5f5240"},41)
d['assets']=[A("wine_barrel_01","hero_barrel",[2.6,5.5,0],scale=2.2),
 A("barrel_01","barrel_0",[-3.2,4.5,0]),A("barrel_01","barrel_1",[4.4,3.4,0]),
 A("wooden_crate_01","crate_0",[-2.6,2.2,0]),A("wooden_crate_02","crate_1",[3.4,1.6,0],rot=20),
 A("normandy_farmhouse","house",[-6,16,0]),A("garden_shed","shed",[8,13,0],rot=-12),
 A("farm_cart","cart",[-5.5,7,0],rot=35),A("rail_fence","fence",[5,8,0],rot=-15),
 A("wooden_ladder","ladder",[6.5,11,0],rot=10),A("lantern_01","lantern",[-1.8,3.6,0]),
 A("metal_jerrycan","can",[1.6,2.4,0]),A("wooden_bucket_01","bucket",[-1.2,1.4,0])]
d['fx']=[splash("wave_splash",[1.5,4.5,0],10),dust("street_dust",[0.0,1.2,0],fr('races',1)),haze([0.88,0.82,0.72])]
d['characters']={"lock":"out/proto_street/lock","who":["farmer","waitress","boy","grandchild","carrier_short","carrier_stocky"],"self_lit":0.55}

v=base('tank',[268,613],{"stone":"#7d6f5c","stone_dark":"#554a3a"},43)
v['assets']=[A("wine_barrel_01","tank",[0,9,0],scale=4.5),
 A("barrel_01","barrel_0",[-4.5,4,0]),A("barrel_01","barrel_1",[4.5,4,0]),
 A("wooden_crate_01","crate_0",[-3,1.5,0]),A("wooden_crate_02","crate_1",[3,1.5,0],rot=-15),
 A("wooden_bucket_01","bucket_0",[1.2,2.6,0]),A("wooden_bucket_01","bucket_1",[-1.4,3.0,0]),
 A("wooden_ladder","ladder",[3.8,7.5,0],rot=-10),A("rail_fence","fence",[-5,7,0],rot=15),
 A("normandy_farmhouse","house",[9,17,0]),A("garden_shed","shed",[-9,14,0],rot=12),
 A("farm_cart","cart",[6,6,0],rot=-30),A("metal_jerrycan","can",[-2.2,2.0,0])]
v['fx']=[dust("tank_dust",[0.0,3.0,0],fr('leaks',1)),haze([0.86,0.8,0.7])]
v['characters']={"lock":"out/proto_tank/lock","who":["grandchild","boy","farmer","carrier_tall","carrier_stocky","waitress"],"self_lit":0.55}

g=base('wave',[614,950],{"stone":"#6e5c46","stone_dark":"#4a3d2c"},47)
g['assets']=[A("wine_barrel_01","tank_ruin",[-3,10,0],scale=3.6,rot=25),
 A("barrel_01","barrel_0",[3.6,3.2,0],rot=40),A("barrel_01","barrel_1",[-3.8,2.4,0],rot=-30),
 A("wooden_crate_01","crate_0",[2.4,1.4,0],rot=35),A("wooden_crate_02","crate_1",[-2.4,4.6,0],rot=-25),
 A("farm_cart","cart",[5.5,7,0],rot=60),A("rail_fence","fence",[-5,8,0],rot=30),
 A("normandy_farmhouse","house",[7,16,0]),A("garden_shed","shed",[-8,13,0],rot=20),
 A("woodentable_01","table",[0.5,5.5,0],rot=15),A("woodenchair_01","chair",[-1.5,3.4,0],rot=50),
 A("lantern_01","lantern",[2.0,4.4,0])]
g['fx']=[splash("burst_splash",[0.0,4.0,0],fr('tears',1)),dust("wave_dust",[0.0,1.5,0],fr('crush',1),color=(0.7,0.55,0.4)),haze([0.82,0.74,0.62])]
g['characters']={"lock":"out/proto_wave/lock","who":["farmer","waitress","boy","grandchild","carrier_short","carrier_tall","sergeant"],"self_lit":0.55}

c=base('aftermath',[951,1318],{"stone":"#77664f","stone_dark":"#504233"},53)
c['assets']=[A("wine_barrel_01","tank_ruin",[4,11,0],scale=3.2,rot=-20),
 A("barrel_01","barrel_0",[-3.4,3.6,0],rot=45),A("wooden_crate_01","crate_0",[2.8,2.0,0],rot=20),
 A("wooden_crate_02","crate_1",[-2.8,5.2,0],rot=-35),A("farm_cart","cart",[-6,8,0],rot=50),
 A("normandy_farmhouse","house",[-7,16,0]),A("garden_shed","shed",[8,14,0],rot=-15),
 A("rail_fence","fence",[5,8,0],rot=-20),A("woodentable_01","table",[0,2.2,0]),
 A("woodenchair_01","chair_0",[-1.5,1.2,0],rot=20),A("woodenchair_01","chair_1",[1.5,1.2,0],rot=-20),
 A("lantern_01","lantern",[1.4,2.8,0]),A("wooden_bucket_01","bucket",[-1.6,2.6,0])]
c['fx']=[dust("after_dust",[0.0,1.5,0],fr('bomb',1)),haze([0.84,0.78,0.68])]
c['characters']={"lock":"out/proto_aftermath/lock","who":["interpreter","sergeant","farmer","waitress","carrier_stocky","spy"],"self_lit":0.55}

for place,dd in (('street',d),('tank',v),('wave',g),('aftermath',c)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

"""Generate episodes/cadaver-synod/places/*/place.json from mary-celeste templates.
Ep25 experiment hook C question-first: dark basilica interior backdrop
(differs from ep22-24). Custom papal_throne/stone_coffin/basilica_arch/
candelabrum assets. fx dust_burst/sparks/splash/haze.
Spans: basilica [0,185], crypt [186,421], verdict [422,756], river [757,1137]."""
import json, os, re
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/cadaver-synod'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-cadaver/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('so',1)-7; B2=fr('deacon',1)-7; B3=fr('they',2)-7
print('END',END,'B1',B1,'B2',B2,'B3',B3)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.20,"white_balance":6800}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.85,0.78,0.62),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":24,"radius":3.0,"height":1.2,"color":list(color),"seed":seed}
def sparks(name,at,frame):
    return {"type":"sparks","name":name,"at":at,"frame":frame,"count":26,"radius":1.4,"height":1.0,"color":[1.0,0.75,0.35],"seed":9}
def splash(name,at,frame):
    return {"type":"splash","name":name,"at":at,"frame":frame,"count":44,"radius":3.2,"height":1.8,"color":[0.30,0.42,0.48],"seed":7}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["farmer","sergeant","spy","carrier_tall","carrier_stocky","carrier_short"]

d=base('basilica',[0,B1],{"stone":"#5d5346","stone_dark":"#40382e"},83)
d['assets']=[A("papal_throne","throne",[0.15,2.6,0],rot=-90),
 A("basilica_arch","arch",[0,9.5,0],rot=90),
 A("candelabrum","cand_0",[-1.9,2.2,0],rot=90),A("candelabrum","cand_1",[2.1,2.6,0],rot=90),
 A("stone_coffin","coffin",[-3.4,4.6,0],rot=18),
 A("woodenchair_01","chair_0",[-2.8,3.4,0],rot=25),A("woodenchair_01","chair_1",[3.2,4.2,0],rot=-30),
 A("woodentable_01","table",[3.8,6.0,0],rot=12),
 A("lantern_01","lantern",[-2.2,1.4,0]),
 A("wooden_crate_01","crate_0",[2.9,1.5,0],rot=-15)]
d['fx']=[dust("trial_dust",[0.0,1.8,0],8),sparks("candle_sparks",[-1.9,2.2,1.4],fr('trial',1)),haze([0.72,0.64,0.52])]
d['characters']={"lock":"out/proto_basilica/lock","who":WHO,"self_lit":0.55}

v=base('crypt',[B1+1,B2],{"stone":"#524a3e","stone_dark":"#38312a"},89)
v['assets']=[A("stone_coffin","hero_coffin",[0.2,2.4,0],rot=-8),
 A("basilica_arch","arch",[0,10.5,0],rot=90),
 A("candelabrum","cand_0",[-2.1,2.0,0],rot=90),A("candelabrum","cand_1",[2.4,3.0,0],rot=90),
 A("papal_throne","throne",[3.6,6.5,0],rot=-90),
 A("wooden_axe","axe",[-1.6,1.5,0],rot=40),
 A("wooden_bucket_01","bucket",[1.8,1.4,0]),
 A("wooden_crate_01","crate_0",[-3.0,3.6,0],rot=20),A("wooden_crate_02","crate_1",[3.4,4.6,0],rot=-25),
 A("boulder_01","rock",[-4.2,6.0,0])]
v['fx']=[dust("dig_dust",[0.0,2.0,0],fr('digs',1)),dust("robe_dust",[0.0,1.8,0],fr('dress',1)),haze([0.66,0.58,0.46])]
v['characters']={"lock":"out/proto_crypt/lock","who":WHO,"self_lit":0.55}

g=base('verdict',[B2+1,B3],{"stone":"#5d5346","stone_dark":"#40382e"},97)
g['assets']=[A("papal_throne","throne",[0.15,2.8,0],rot=-90),
 A("basilica_arch","arch",[0,9.5,0],rot=90),
 A("candelabrum","cand_0",[-2.0,2.4,0],rot=90),A("candelabrum","cand_1",[2.2,2.4,0],rot=90),
 A("stone_coffin","coffin",[3.6,5.2,0],rot=-20),
 A("woodenchair_01","chair_0",[-3.0,4.0,0],rot=30),A("woodenchair_01","chair_1",[-3.8,5.6,0],rot=10),
 A("woodentable_01","table",[-3.4,6.8,0],rot=-8),
 A("lantern_01","lantern",[2.6,1.5,0])]
g['fx']=[sparks("verdict_sparks",[0.0,2.4,1.6],fr('guilty',1)),dust("court_dust",[0.0,1.8,0],fr('screams',1)),haze([0.72,0.64,0.52])]
g['characters']={"lock":"out/proto_verdict/lock","who":WHO,"self_lit":0.55}

c=base('river',[B3+1,END-1],{"stone":"#4c4a42","stone_dark":"#33322c"},101)
c['assets']=[A("stone_coffin","coffin",[0.4,3.2,0],rot=14),
 A("papal_throne","throne",[-3.8,6.8,0],rot=-90),
 A("basilica_arch","arch",[0,11.5,0],rot=90),
 A("candelabrum","cand_0",[-2.2,2.4,0],rot=90),A("candelabrum","cand_1",[2.6,3.4,0],rot=90),
 A("coast_land_rocks_01","rocks_0",[-3.4,3.8,0]),A("coast_land_rocks_01","rocks_1",[4.0,5.4,0],rot=40),
 A("dead_tree_trunk","tree",[5.2,8.0,0]),
 A("wooden_axe","axe",[-1.5,1.6,0],rot=-35),
 A("barrel_01","barrel",[3.0,1.8,0])]
c['fx']=[splash("tiber_splash",[0.4,3.4,0],fr('river',1)),dust("bank_dust",[0.0,1.8,0],fr('cut',1)),haze([0.60,0.62,0.60])]
c['characters']={"lock":"out/proto_river/lock","who":WHO,"self_lit":0.55}

for place,dd in (('basilica',d),('crypt',v),('verdict',g),('river',c)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

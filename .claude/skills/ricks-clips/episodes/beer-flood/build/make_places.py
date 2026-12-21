"""Generate episodes/beer-flood/places/*/place.json from mary-celeste templates.
Ep26 experiment hook A event-first, short slot: warm amber brewery backdrop
(differs from ep23-25). Custom giant_vat asset. fx splash/dust_burst/haze.
Spans: brewery [0,B1], street [B1+1,B2], court [B2+1,END-1]."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/beer-flood'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-beer/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('over',1)-7; B2=fr('but',1)-7
print('END',END,'B1',B1,'B2',B2)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.20,"white_balance":6800}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.85,0.78,0.62),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":24,"radius":3.0,"height":1.2,"color":list(color),"seed":seed}
def splash(name,at,frame,color=(0.30,0.18,0.08)):
    return {"type":"splash","name":name,"at":at,"frame":frame,"count":60,"radius":3.4,"height":2.2,"color":list(color),"seed":7}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["farmer","sergeant","spy","carrier_tall","carrier_stocky","carrier_short"]

d=base('brewery',[0,B1],{"stone":"#7a6248","stone_dark":"#57432f"},107)
d['assets']=[A("giant_vat","hero_vat",[0.2,3.4,0]),
 A("giant_vat","vat_2",[4.6,7.5,0]),
 A("barrel_01","barrel_0",[-2.2,2.0,0]),A("barrel_01","barrel_1",[-2.9,3.0,0],rot=30),
 A("wine_barrel_01","barrel_2",[3.0,2.2,0]),
 A("wooden_crate_01","crate_0",[2.6,1.4,0],rot=-15),
 A("normandy_farmhouse","brewhouse",[-4.5,11.0,0],rot=15),
 A("lantern_01","lantern",[-1.8,1.2,0]),
 A("farm_cart","cart",[-4.2,5.5,0],rot=40)]
d['fx']=[splash("vat_burst",[0.2,2.2,0],fr('bursts',1)),splash("wave_hit",[0.0,1.6,0],6),
         dust("burst_dust",[0.0,2.0,0],fr('blast',1)),haze([0.80,0.68,0.50])]
d['characters']={"lock":"out/proto_brewery/lock","who":WHO,"self_lit":0.55}

v=base('street',[B1+1,B2],{"stone":"#6e5f4c","stone_dark":"#4c4033"},109)
v['assets']=[A("normandy_farmhouse","house_0",[-3.6,8.5,0],rot=10),
 A("normandy_farmhouse","house_1",[4.2,10.5,0],rot=-18),
 A("giant_vat","vat_far",[0.5,13.0,0]),
 A("barrel_01","barrel_0",[-1.9,1.8,0],rot=70),A("barrel_01","barrel_1",[2.4,2.6,0],rot=-50),
 A("wooden_crate_01","crate_0",[1.6,1.3,0],rot=25),A("wooden_crate_02","crate_1",[-2.8,3.6,0],rot=-30),
 A("rail_fence","fence",[3.4,5.0,0],rot=20),
 A("wooden_ladder","ladder",[-3.2,5.2,0],rot=15)]
v['fx']=[splash("street_wave",[0.0,2.4,0],fr('flood',1)),splash("crush_splash",[0.0,2.0,0],fr('crush',1)),
         dust("rubble_dust",[0.0,2.2,0],fr('houses',1)),haze([0.72,0.62,0.48])]
v['characters']={"lock":"out/proto_street/lock","who":WHO,"self_lit":0.55}

g=base('court',[B2+1,END-1],{"stone":"#655847","stone_dark":"#453b2f"},113)
g['assets']=[A("papal_throne","bench",[0.15,3.0,0],rot=-90),
 A("basilica_arch","arch",[0,10.0,0],rot=90),
 A("woodentable_01","table",[-2.6,3.2,0],rot=12),
 A("woodenchair_01","chair_0",[2.8,3.6,0],rot=-25),A("woodenchair_01","chair_1",[-3.4,5.0,0],rot=30),
 A("candelabrum","cand_0",[-2.0,2.2,0],rot=90),A("candelabrum","cand_1",[2.3,2.6,0],rot=90),
 A("barrel_01","barrel",[3.6,5.6,0]),
 A("lantern_01","lantern",[1.9,1.4,0])]
g['fx']=[dust("court_dust",[0.0,1.8,0],fr('court',1)),haze([0.70,0.62,0.50])]
g['characters']={"lock":"out/proto_court/lock","who":WHO,"self_lit":0.55}

for old in os.listdir(DST):
    shutil.rmtree(os.path.join(DST,old))
for place,dd in (('brewery',d),('street',v),('court',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

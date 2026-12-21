"""Generate episodes/mary-toft/places/*/place.json from mary-celeste templates.
Ep27 hook B number-first: cool sage cottage / pale stone London / dusk street
backdrop (differs ep24-26). Custom rabbit_prop. fx dust_burst/haze only.
Spans: cottage [0,B1], london [B1+1,B2], street [B2+1,END-1]."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/mary-toft'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-toft/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('writes',1)-7; B2=fr('walks',1)-7
print('END',END,'B1',B1,'B2',B2)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.20,"white_balance":6800}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.82,0.84,0.74),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":24,"radius":3.0,"height":1.2,"color":list(color),"seed":seed}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["farmer","sergeant","spy","carrier_tall","carrier_stocky","carrier_short"]

d=base('cottage',[0,B1],{"stone":"#6f7a5e","stone_dark":"#4c5540"},127)
d['assets']=[A("woodentable_01","table",[0.1,2.6,0]),
 A("rabbit_prop","hero_rabbit",[0.1,2.55,0.78],rot=-90,scale=1.7),
 A("rabbit_prop","rabbit_2",[-1.5,1.7,0],rot=-60,scale=1.1),
 A("rabbit_prop","rabbit_3",[1.7,3.6,0],rot=-120,scale=1.0),
 A("wicker_basket_01","basket",[-2.3,3.0,0]),
 A("woodenchair_01","chair",[2.5,2.4,0],rot=-25),
 A("normandy_farmhouse","cottage_house",[-3.8,10.5,0],rot=12),
 A("lantern_01","lantern",[-1.7,1.3,0]),
 A("barrel_01","barrel",[3.4,4.6,0]),
 A("rail_fence","fence",[3.8,7.0,0],rot=20)]
d['fx']=[dust("cottage_dust",[0.0,2.0,0],fr('england',1)),haze([0.74,0.78,0.66])]
d['characters']={"lock":"out/proto_cottage/lock","who":WHO,"self_lit":0.55}

v=base('london',[B1+1,B2],{"stone":"#7c7f7a","stone_dark":"#565a54"},131)
v['assets']=[A("basilica_arch","arch",[0,10.5,0],rot=90),
 A("papal_throne","exam_chair",[0.15,3.4,0],rot=-90),
 A("woodentable_01","table",[-2.2,2.8,0],rot=10),
 A("rabbit_prop","rabbit_table",[-2.2,2.75,0.78],rot=-80,scale=1.3),
 A("rabbit_prop","rabbit_floor",[1.9,2.2,0],rot=-110,scale=1.1),
 A("candelabrum","cand_0",[-3.0,4.4,0],rot=90),A("candelabrum","cand_1",[3.1,4.8,0],rot=90),
 A("woodenchair_01","chair_0",[2.8,3.8,0],rot=-25),A("woodenchair_01","chair_1",[-3.4,5.6,0],rot=30),
 A("lantern_01","lantern",[1.8,1.4,0])]
v['fx']=[dust("london_dust",[0.0,2.0,0],fr('believes',1)),haze([0.72,0.74,0.70])]
v['characters']={"lock":"out/proto_london/lock","who":WHO,"self_lit":0.55}

g=base('street',[B2+1,END-1],{"stone":"#66685e","stone_dark":"#45473e"},137)
g['assets']=[A("normandy_farmhouse","house_0",[-3.8,9.0,0],rot=10),
 A("normandy_farmhouse","house_1",[4.4,11.0,0],rot=-18),
 A("rail_fence","fence",[3.2,5.2,0],rot=20),
 A("farm_cart","cart",[-3.6,5.8,0],rot=40),
 A("barrel_01","barrel",[2.2,2.6,0]),A("wooden_crate_01","crate",[-2.0,2.2,0],rot=25),
 A("lantern_01","lantern",[1.7,1.4,0]),
 A("rabbit_prop","rabbit_street",[-1.4,3.4,0],rot=-70,scale=1.0)]
g['fx']=[dust("street_dust",[0.0,2.0,0],fr('doctors',1)),haze([0.70,0.72,0.64])]
g['characters']={"lock":"out/proto_street/lock","who":WHO,"self_lit":0.55}

for old in os.listdir(DST):
    shutil.rmtree(os.path.join(DST,old))
for place,dd in (('cottage',d),('london',v),('street',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

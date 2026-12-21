"""Ep28 Pig War places. Asset pack 2026-12-22 mandatory."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/pig-war'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-pig/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('britain',1)-7; B2=fr('both',1)-7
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
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,"material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); d.pop('scatter',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["farmer","sergeant","spy","carrier_tall","carrier_stocky","carrier_short"]
d=base('patch',[0,B1],{"stone":"#5e7a3e","stone_dark":"#3e5626"},141)
d['assets']=[A("backdrop_dawn","sky",[0,0,0]),A("ground_grass","ground",[0,3.0,0.02]),
 A("pig","hero_pig",[0.1,2.7,0],rot=-90,scale=1.9),
 A("musket","musket",[-1.15,2.15,0.55],rot=35,scale=1.15),
 A("rail_fence","fence",[3.6,6.5,0],rot=20),
 A("sheep","sheep_0",[-3.2,5.6,0],rot=-60,scale=1.1),
 A("chicken","chicken_0",[2.1,3.4,0],rot=-110,scale=1.2),
 A("hay_bale","hay",[-2.6,3.8,0]),A("signpost","sign",[3.1,4.8,0],rot=-15),
 A("wooden_bucket_01","bucket",[-1.9,1.8,0])]
d['fx']=[dust("patch_dust",[0.0,2.2,0],fr('potatoes',1)),haze([0.80,0.78,0.64])]
d['characters']={"lock":"out/proto_patch/lock","who":WHO,"self_lit":0.55}
v=base('shore',[B1+1,B2],{"stone":"#7a6a4e","stone_dark":"#54462e"},149)
v['assets']=[A("backdrop_dusk","sky",[0,0,0]),A("ground_sand","ground",[0,2.0,0.02]),
 A("liquid_surface","sea",[0,9.5,0.05],scale=1.4),
 A("sailing_ship","warship",[-2.6,10.5,0],rot=-90,scale=1.15),
 A("sailing_ship","warship_2",[3.8,12.5,0],rot=-90,scale=0.85),
 A("rowboat","boat",[2.4,5.2,0],rot=30),
 A("cannon","cannon_0",[-2.4,3.6,0],rot=-90),
 A("cannon","cannon_1",[2.9,3.1,0],rot=-90,scale=0.9),
 A("musket","musket",[0.9,2.2,0.55],rot=20,scale=1.1),
 A("barrel_01","barrel",[-3.4,2.6,0])]
v['fx']=[{"type":"splash","name":"shore_splash","at":[2.4,5.2,0],"frame":fr('lands',1),"count":30,"radius":2.0,"height":1.0,"color":[0.75,0.82,0.88],"seed":7},haze([0.78,0.68,0.55])]
v['characters']={"lock":"out/proto_shore/lock","who":WHO,"self_lit":0.55}
g=base('camp',[B2+1,END-1],{"stone":"#5c6e46","stone_dark":"#3c4c2c"},151)
g['assets']=[A("backdrop_dawn","sky",[0,0,0]),A("ground_grass","ground",[0,3.0,0.02]),
 A("crowd_silhouettes","troops",[0,7.6,0],rot=180,scale=1.15),
 A("cannon","cannon_0",[-3.0,4.2,0],rot=-90),
 A("cannon","cannon_1",[3.2,4.6,0],rot=-90,scale=0.9),
 A("long_table","table",[0.1,2.9,0],rot=90),
 A("document_scroll","order",[0.1,2.85,0.8],rot=180,scale=0.8),
 A("pig","pig_memorial",[-1.7,2.5,0],rot=-90,scale=1.25),
 A("soldier_helmet","helmet",[1.55,2.6,0.82],scale=1.3),
 A("signpost","sign",[-3.4,6.0,0],rot=15),
 A("lantern_glow","lantern",[2.2,2.0,0])]
g['fx']=[dust("camp_dust",[0.0,2.4,0],fr('casualty',1)),haze([0.76,0.78,0.64])]
g['characters']={"lock":"out/proto_camp/lock","who":WHO,"self_lit":0.55}
for old in os.listdir(DST):
    shutil.rmtree(os.path.join(DST,old))
for place,dd in (('patch',d),('shore',v),('camp',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',[a['asset'] for a in dd['assets']])

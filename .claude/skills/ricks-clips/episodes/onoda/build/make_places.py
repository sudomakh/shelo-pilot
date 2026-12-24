"""Ep30 Onoda places. Asset pack mandatory; backdrops rot=-90 into frame."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/onoda'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-onoda/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('leaflets',1)-7; B2=fr('february',1)-7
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
WHO=["spy","waitress","grandchild","carrier_short","interpreter","carrier_tall"]
d=base('jungle',[0,B1],{"stone":"#4e6b34","stone_dark":"#33491f"},181)
d['assets']=[A("backdrop_dawn","sky",[0,0,0],rot=-90),
 A("ground_grass","ground",[0,3.0,0.02]),
 A("island_tree_02","tree_a",[-3.2,6.0,0],scale=1.3),
 A("island_tree_02","tree_b",[3.4,6.8,0],rot=70,scale=1.1),
 A("fern_02","fern_a",[-2.2,3.4,0],scale=1.6),
 A("fern_02","fern_b",[2.4,3.8,0],scale=1.4),
 A("shrub_03","shrub_a",[-3.6,4.6,0],scale=1.5),
 A("shrub_04","shrub_b",[3.8,5.0,0],scale=1.5),
 A("musket","rifle",[0.9,2.4,0.55],rot=-25),
 A("signpost","sign",[-3.0,4.4,0],rot=-15),
 A("wooden_crate_01","crate",[2.7,2.4,0]),
 A("lantern_glow","lantern",[-2.5,2.3,0])]
d['fx']=[dust("jungle_dust",[0.0,2.6,0],fr('never',1)),haze([0.72,0.80,0.60])]
d['characters']={"lock":"out/proto_jungle/lock","who":WHO,"self_lit":0.55}
v=base('camp',[B1+1,B2],{"stone":"#6b5a34","stone_dark":"#4a3d22"},187)
v['assets']=[A("backdrop_dusk","sky",[0,0,0],rot=-90),
 A("ground_dirt","ground",[0,3.0,0.02]),
 A("island_tree_02","tree_a",[-3.4,6.4,0],scale=1.2),
 A("fern_02","fern_a",[2.6,3.6,0],scale=1.5),
 A("shrub_03","shrub_a",[3.7,5.2,0],scale=1.4),
 A("document_scroll","leaflet",[0.3,3.0,0.85],rot=180,scale=0.9),
 A("document_scroll","leaflet_b",[-1.8,3.8,0.4],rot=160,scale=0.7),
 A("sword","sword",[1.6,2.5,0.5],rot=20),
 A("musket","rifle",[-1.2,2.4,0.55],rot=30),
 A("lantern_glow","lantern",[2.4,2.2,0]),
 A("wooden_crate_02","crate",[-2.8,2.5,0]),
 A("signpost","sign",[3.2,4.6,0],rot=15)]
v['fx']=[dust("camp_dust",[0.0,2.6,0],fr('alone',1)),haze([0.78,0.66,0.52])]
v['characters']={"lock":"out/proto_camp/lock","who":WHO,"self_lit":0.55}
g=base('shore',[B2+1,END-1],{"stone":"#8a7a4e","stone_dark":"#5e5236"},191)
g['assets']=[A("backdrop_dawn","sky",[0,0,0],rot=-90),
 A("ground_sand","ground",[0,3.0,0.02]),
 A("liquid_surface","sea",[0,9.5,0.05]),
 A("rowboat","boat",[-3.0,6.6,0],rot=35),
 A("crowd_silhouettes","onlookers",[0.6,7.4,0],rot=180,scale=1.05),
 A("document_scroll","orders",[0.2,3.1,0.85],rot=180,scale=0.9),
 A("sword","sword",[-1.4,2.5,0.5],rot=-20),
 A("signpost","sign",[3.3,4.5,0],rot=15),
 A("fern_02","fern_a",[-3.4,4.2,0],scale=1.4),
 A("lantern_glow","lantern",[2.5,2.2,0])]
g['fx']=[dust("shore_dust",[0.0,2.6,0],fr('surrenders',1)),haze([0.84,0.78,0.62])]
g['characters']={"lock":"out/proto_shore/lock","who":WHO,"self_lit":0.55}
for old in os.listdir(DST):
    shutil.rmtree(os.path.join(DST,old))
for place,dd in (('jungle',d),('camp',v),('shore',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',[a['asset'] for a in dd['assets']])

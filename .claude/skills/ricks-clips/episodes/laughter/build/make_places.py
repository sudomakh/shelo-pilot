"""Ep29 Tanganyika Laughter places. Asset pack 2026-12-22 mandatory.
Backdrop cycloramas rotated rot=-90 so bands sit behind +Y in frame
(ep28 lesson: default rot leaves wall behind -X, sky read flat)."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/laughter'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-laugh/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('home',1)-7; B2=fr('doctors',1)-7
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
# classroom interior: interior_room open toward +X/+Y, camera at -Y looking +Y
d=base('class',[0,B1],{"stone":"#8a6f4d","stone_dark":"#5e4a30"},161)
d['assets']=[A("interior_room","room",[0,4.6,0],rot=180,scale=1.25),
 A("ground_woodfloor","floor",[0,2.6,0.01]),
 A("long_table","desk_0",[-1.3,3.1,0],rot=90),
 A("long_table","desk_1",[1.5,3.4,0],rot=90),
 A("long_table","teacher_desk",[0,5.6,0],rot=90,scale=1.1),
 A("bookshelf","shelf",[-3.1,5.4,0],rot=180),
 A("bonnet","bonnet_0",[-1.3,3.05,0.8],scale=1.2),
 A("document_scroll","register",[0.2,5.55,0.85],rot=180,scale=0.8),
 A("candle_cluster","candles",[2.6,4.8,0]),
 A("oil_lamp","lamp",[-2.7,2.4,0])]
d['fx']=[dust("class_dust",[0.0,2.6,0],fr('spreads',1)),haze([0.84,0.78,0.62])]
d['characters']={"lock":"out/proto_class/lock","who":WHO,"self_lit":0.55}
# village street: backdrop dawn rotated into frame behind +Y
v=base('village',[B1+1,B2],{"stone":"#9a7a4e","stone_dark":"#6e5636"},167)
v['assets']=[A("backdrop_dawn","sky",[0,0,0],rot=-90),
 A("ground_dirt","ground",[0,3.0,0.02]),
 A("street_townhouse_a","house_a",[-3.4,7.0,0],rot=180),
 A("street_townhouse_b","house_b",[3.6,7.4,0],rot=180),
 A("street_lamp","lamp",[2.5,4.6,0]),
 A("crowd_silhouettes","villagers",[0,6.2,0],rot=180,scale=1.1),
 A("signpost","sign",[-2.9,4.2,0],rot=-15),
 A("chicken","chicken_0",[1.9,3.2,0],rot=-110,scale=1.2),
 A("dog","dog_0",[-2.0,3.0,0],rot=-70),
 A("wooden_bucket_01","bucket",[2.8,2.2,0])]
v['fx']=[dust("village_dust",[0.0,2.6,0],fr('village',1)),haze([0.82,0.74,0.58])]
v['characters']={"lock":"out/proto_village/lock","who":WHO,"self_lit":0.55}
# schoolyard finale at dusk: doctor verdict + teaser
g=base('yard',[B2+1,END-1],{"stone":"#6e7a46","stone_dark":"#49542c"},173)
g['assets']=[A("backdrop_dusk","sky",[0,0,0],rot=-90),
 A("ground_grass","ground",[0,3.0,0.02]),
 A("crowd_silhouettes","pupils",[0,7.0,0],rot=180,scale=1.15),
 A("long_table","exam_table",[0.1,3.2,0],rot=90),
 A("document_scroll","report",[0.1,3.15,0.85],rot=180,scale=0.85),
 A("bookshelf","shelf",[-3.2,5.6,0],rot=180),
 A("street_townhouse_b","school",[3.8,7.6,0],rot=180),
 A("lantern_glow","lantern",[2.2,2.2,0]),
 A("bonnet","bonnet_0",[-1.6,2.6,0.05],scale=1.3),
 A("signpost","sign",[-3.3,4.4,0],rot=15)]
g['fx']=[dust("yard_dust",[0.0,2.6,0],fr('contagious',1)),haze([0.78,0.66,0.52])]
g['characters']={"lock":"out/proto_yard/lock","who":WHO,"self_lit":0.55}
for old in os.listdir(DST):
    shutil.rmtree(os.path.join(DST,old))
for place,dd in (('class',d),('village',v),('yard',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',[a['asset'] for a in dd['assets']])

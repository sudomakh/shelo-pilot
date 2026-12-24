"""Ep31 Battle of LA places. Night scene, asset pack mandatory, backdrops rot=-90."""
import json, os, re, shutil
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/la'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-la/words.json'))
k=lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('searchlights',1)-7; B2=fr('dawn',1)-7
print('END',END,'B1',B1,'B2',B2)
NIGHT={"preset":"night","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.05,"white_balance":5600}
DAWN={"preset":"golden","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.15,"white_balance":6200}
def haze(color,density=0.004):
    return {"type":"haze","name":"night_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.7,0.72,0.8),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":24,"radius":3.0,"height":1.2,"color":list(color),"seed":seed}
def base(place_id,frames,palette,seed,light):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(light)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,"material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); d.pop('scatter',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["spy","waitress","grandchild","carrier_short","interpreter","carrier_tall"]
d=base('street',[0,B1],{"stone":"#2c3242","stone_dark":"#1c2130"},211,NIGHT)
d['assets']=[A("backdrop_night","sky",[0,0,0],rot=-90),
 A("cobblestone_ground","ground",[0,3.0,0.02]),
 A("street_townhouse_a","house_a",[-3.6,6.2,0],rot=-90),
 A("street_townhouse_b","house_b",[3.6,6.6,0],rot=-90),
 A("street_lamp","lamp_a",[-2.6,3.6,0]),
 A("street_lamp","lamp_b",[2.8,4.2,0]),
 A("cannon","gun",[1.4,3.0,0],rot=115),
 A("glowing_orb","searchlight",[-1.6,3.2,0.4],scale=1.4),
 A("lantern_glow","lantern",[-2.4,2.3,0]),
 A("signpost","sign",[3.1,4.8,0],rot=15)]
d['fx']=[dust("street_dust",[0.0,2.6,0],fr('sirens',1)),haze([0.25,0.3,0.45])]
d['characters']={"lock":"out/proto_street/lock","who":WHO,"self_lit":0.55}
v=base('battery',[B1+1,B2],{"stone":"#333a2c","stone_dark":"#22281c"},217,NIGHT)
v['assets']=[A("backdrop_storm","sky",[0,0,0],rot=-90),
 A("ground_dirt","ground",[0,3.0,0.02]),
 A("cannon","gun_a",[-1.8,3.4,0],rot=100,scale=1.2),
 A("cannon","gun_b",[1.9,3.8,0],rot=80,scale=1.2),
 A("glowing_orb","searchlight_a",[-2.8,4.6,0.4],scale=1.6),
 A("glowing_orb","searchlight_b",[2.9,5.0,0.4],scale=1.6),
 A("crowd_silhouettes","crew",[0.4,6.8,0],rot=180,scale=1.0),
 A("wooden_crate_01","ammo",[2.6,2.4,0]),
 A("wooden_crate_02","ammo_b",[-2.7,2.5,0]),
 A("soldier_helmet","helmet",[0.9,2.4,0.55],scale=1.6),
 A("lantern_glow","lantern",[-2.4,2.3,0])]
v['fx']=[{"type":"sparks","name":"shell_bursts","at":[0.0,4.5,2.5],"frame":fr('fire',1),"count":40,"radius":3.5,"height":2.0,"color":[1.0,0.8,0.4],"seed":9},
 dust("battery_dust",[0.0,2.6,0],fr('hour',1)),haze([0.3,0.32,0.42])]
v['characters']={"lock":"out/proto_battery/lock","who":WHO,"self_lit":0.55}
g=base('dawn',[B2+1,END-1],{"stone":"#5e5a4e","stone_dark":"#403d34"},223,DAWN)
g['assets']=[A("backdrop_dawn","sky",[0,0,0],rot=-90),
 A("cobblestone_ground","ground",[0,3.0,0.02]),
 A("street_townhouse_a","house_a",[-3.6,6.4,0],rot=-90),
 A("street_townhouse_b","house_b",[3.6,6.8,0],rot=-90),
 A("street_lamp","lamp",[-2.6,3.8,0]),
 A("document_scroll","newspaper",[0.3,3.0,0.85],rot=180,scale=0.9),
 A("crowd_silhouettes","residents",[0.6,7.0,0],rot=180,scale=1.0),
 A("cannon","gun",[2.2,3.6,0],rot=115),
 A("signpost","sign",[3.2,4.8,0],rot=15),
 A("lantern_glow","lantern",[-2.4,2.3,0])]
g['fx']=[dust("dawn_dust",[0.0,2.6,0],fr('navy',1)),haze([0.7,0.62,0.5])]
g['characters']={"lock":"out/proto_dawn/lock","who":WHO,"self_lit":0.55}
if os.path.isdir(DST): shutil.rmtree(DST)
for place,dd in (('street',d),('battery',v),('dawn',g)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',[a['asset'] for a in dd['assets']])

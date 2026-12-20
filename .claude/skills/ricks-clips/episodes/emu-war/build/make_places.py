"""Generate episodes/emu-war/places/*/place.json from mary-celeste templates.
Ep24 experiment hook B: dry red-dirt/golden wheat backdrop (differs from ep21-23).
Custom emu_bird asset (library/assets/custom/emu_bird). fx dust_burst/sparks/haze."""
import json, os, re
SRC='/home/hatch/workspace/tales-in-sticks/shelo-setup/gh-pilot/.claude/skills/ricks-clips/episodes/mary-celeste/places'
HERE=os.path.dirname(os.path.abspath(__file__)); DST=os.path.join(os.path.dirname(HERE),'places')
EP='episodes/emu-war'
W=json.load(open('/home/hatch/workspace/tales-in-sticks/ep-emu/words.json'))
k=lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('major',1)-7; B2=fr('meredith',2)-7
print('END',END,'B1',B1,'B2',B2)
DAY={"preset":"day","key_dir":[0.62,-0.55,0.56],"view_transform":"Khronos PBR Neutral","exposure":0.233,"white_balance":8037.6}
def haze(color,density=0.004):
    return {"type":"haze","name":"day_haze","center":[0,0,10],"size":[200,200,20],"color":color,"density":density}
def dust(name,at,frame,color=(0.85,0.7,0.5),seed=5):
    return {"type":"dust_burst","name":name,"at":at,"frame":frame,"count":24,"radius":3.0,"height":1.2,"color":list(color),"seed":seed}
def sparks(name,at,frame):
    return {"type":"sparks","name":name,"at":at,"frame":frame,"count":30,"radius":1.5,"height":1.0,"color":[1.0,0.8,0.4],"seed":9}
def base(place_id,frames,palette,seed):
    d=json.load(open(os.path.join(SRC,'shore','place.json')))
    d['place_id']=place_id; d['episode']=EP; d['frames']=frames; d['camera']={'frames':frames}
    d['palette']=palette; d['light']=dict(DAY)
    d['terrain']={"size":[240,240],"res":120,"height":2.0,"seed":seed,
                  "material":{"name":"stone","color":palette['stone']}}
    d.pop('strips',None); return d
def A(asset,name,at,**o): return {"asset":asset,"name":name,"at":at,**o}
WHO=["farmer","sergeant","carrier_tall","carrier_stocky","carrier_short","spy"]
def flock(prefix,rows):
    return [A("emu_bird","%s_%d"%(prefix,i),[x,y,0],scale=s,rot=r) for i,(x,y,s,r) in enumerate(rows)]

d=base('wheatfield',[0,B1],{"stone":"#c49a68","stone_dark":"#8a6a44"},61)
d['assets']=[A("emu_bird","hero_emu",[0.3,2.1,0],scale=1.25)]+flock('emu',[
 (-2.2,3.6,1.0,15),(2.4,4.2,0.95,-20),(-3.6,5.5,0.9,30),(3.8,6.0,0.85,-35),
 (-1.5,7.0,0.8,10),(1.8,8.0,0.75,-15),(-4.5,8.5,0.7,25),(4.6,9.5,0.65,-25)])+[
 A("hay_bale","hay_0",[-3.0,2.6,0]),A("hay_bale","hay_1",[3.4,3.0,0],rot=30),
 A("hay_bale","hay_2",[-5.0,6.5,0],rot=-20),A("rail_fence","fence",[4.8,7.5,0],rot=-18),
 A("dead_tree_trunk","tree",[-6.5,10,0]),A("shrub_03","shrub_0",[-2.8,1.4,0]),
 A("grass_medium_02","grass_0",[2.0,1.2,0]),A("normandy_farmhouse","house",[8,17,0]),
 A("garden_shed","shed",[-8.5,14,0],rot=12),A("wooden_crate_01","crate_0",[-1.9,0.9,0])]
d['fx']=[dust("emu_dust",[0.3,2.0,0],8),dust("field_dust",[0.0,1.5,0],fr('destroying',1)),haze([0.92,0.84,0.7])]
d['characters']={"lock":"out/proto_wheatfield/lock","who":WHO,"self_lit":0.55}

v=base('ambush',[B1+1,B2],{"stone":"#b98a5a","stone_dark":"#7d5c3a"},67)
v['assets']=[A("emu_bird","hero_emu",[1.6,3.2,0],scale=1.15,rot=-30)]+flock('emu',[
 (-2.6,4.6,1.0,40),(3.6,5.4,0.9,-50),(-4.2,6.8,0.85,55),(0.5,7.6,0.8,-10),
 (-1.8,9.0,0.7,35),(4.8,9.8,0.65,-60)])+[
 A("wooden_crate_01","crate_0",[-0.8,1.6,0]),A("wooden_crate_02","crate_1",[0.9,1.4,0],rot=-15),
 A("barrel_01","barrel_0",[-2.0,2.4,0]),A("farm_cart","cart",[4.2,4.6,0],rot=-35),
 A("rail_fence","fence",[-5,7.5,0],rot=18),A("dead_tree_trunk","tree",[6.5,11,0]),
 A("hay_bale","hay_0",[-3.8,3.4,0]),A("garden_shed","shed",[-8.5,14,0],rot=10),
 A("shrub_04","shrub_0",[2.6,1.8,0]),A("metal_jerrycan","can",[-1.4,1.0,0])]
v['fx']=[sparks("gun_sparks",[0.0,2.2,0],fr('bullets',1)),dust("ambush_dust",[0.0,2.0,0],fr('split',1)),
 dust("truck_dust",[3.5,4.0,0],fr('truck',1)),haze([0.9,0.8,0.66])]
v['characters']={"lock":"out/proto_ambush/lock","who":WHO,"self_lit":0.55}

c=base('retreat',[B2+1,END-1],{"stone":"#a87f52","stone_dark":"#71543a"},71)
c['assets']=flock('emu',[(2.8,5.0,1.05,-15),(-3.2,6.2,0.9,20),(4.6,7.8,0.8,-30),
 (-1.6,9.2,0.7,12),(0.8,11,0.6,-8)])+[
 A("farm_cart","cart",[-4.6,5.6,0],rot=45),A("wooden_crate_01","crate_0",[2.6,2.0,0],rot=20),
 A("wooden_crate_02","crate_1",[-2.7,2.6,0],rot=-25),A("barrel_01","barrel_0",[-3.4,3.8,0],rot=40),
 A("rail_fence","fence",[5,8,0],rot=-20),A("garden_shed","shed",[8,14,0],rot=-14),
 A("normandy_farmhouse","house",[-8,16,0]),A("dead_tree_trunk","tree",[-6,10.5,0]),
 A("hay_bale","hay_0",[3.6,3.6,0]),A("lantern_01","lantern",[1.5,2.8,0])]
c['fx']=[dust("retreat_dust",[0.0,1.8,0],fr('withdraws',1)),haze([0.88,0.78,0.64])]
c['characters']={"lock":"out/proto_retreat/lock","who":WHO,"self_lit":0.55}

for place,dd in (('wheatfield',d),('ambush',v),('retreat',c)):
    os.makedirs(os.path.join(DST,place),exist_ok=True)
    with open(os.path.join(DST,place,'place.json'),'w') as f:
        json.dump(dd,f,indent=1,ensure_ascii=False)
    print(place,'frames',dd['frames'],'assets',len(dd['assets']),
          'fx',[x['type'] for x in dd['fx']],'who',dd['characters']['who'])

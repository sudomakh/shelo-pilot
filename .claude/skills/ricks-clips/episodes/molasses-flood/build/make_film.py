"""Writes episodes/molasses-flood/film.json. 4 places: street/tank/wave/aftermath.
Experiment ep23 (hook A event-first): station per sentence (shot <=~3s),
wide/medium/close-up rotation, camera_life push-in every shot, first frame
mid-action hero close-up low angle."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-molasses'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
SPANS = {'street':[0,267],'tank':[268,613],'wave':[614,950],'aftermath':[951,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='farmer',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
# hero close-up: camera 3.1m from hero, low angle (cam z=1.0, aim z=1.25)
takes=[
 dict(id='t_street',place='street',stations=[
  St(0,[-0.7,-2.5,1.0],[0.1,0.7,1.25],lens=40,subj='farmer',framing='M',hold=0.15),
  St(['races',1],[2.2,-0.8,1.4],[-0.2,1.4,1.2],lens=32,subj='waitress',lead=3,hold=0.15,travel=1.6,**C),
  St(['hour',1],[-2.4,-0.6,1.3],[0.7,1.7,1.25],lens=36,subj='carrier_stocky',lead=3,hold=0.15,travel=1.6),
  St(['lunchtime',1],[-2.6,-1.4,1.7],[0.6,2.4,1.15],lens=28,subj='boy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['1919',1],[2.8,0.4,1.5],[-0.6,2.2,1.2],lens=30,subj='carrier_short',lead=3,hold=0.15,travel=1.6),
  St(['crowded',1],[1.6,-1.8,1.2],[-0.4,1.0,1.3],lens=38,subj='grandchild',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_tank',place='tank',join_in='push',join_in_frames=6,stations=[
  St(['above',1],[-1.4,-2.8,0.9],[0.2,2.2,1.6],lens=30,subj='grandchild',framing='W',lead=6,hold=0.15),
  St(['holding',1],[-2.6,-0.4,1.4],[0.7,1.8,1.3],lens=34,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['gallons',1],[2.4,-0.6,1.5],[-0.3,1.2,1.25],lens=35,subj='boy',lead=3,hold=0.15,travel=1.6,**C),
  St(['leaks',1],[-2.2,0.2,1.3],[0.8,1.6,1.2],lens=38,subj='grandchild',lead=3,hold=0.15,travel=1.6),
  St(['buckets',1],[1.8,-1.6,1.1],[-0.2,0.9,1.3],lens=40,subj='boy',lead=3,hold=0.15,travel=1.6,**C),
  St(['steel',1],[-1.8,-2.2,1.6],[0.4,2.6,1.4],lens=30,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['tests',1],[2.2,-1.2,1.25],[-0.3,1.3,1.3],lens=38,subj='carrier_stocky',lead=3,hold=0.15,travel=1.6,**C)]),
 dict(id='t_wave',place='wave',join_in='push',join_in_frames=6,stations=[
  St(['rivets',1],[0.9,-2.4,1.0],[-0.1,0.8,1.3],lens=40,subj='farmer',lead=6,hold=0.15),
  St(['machine-gun',1],[2.2,-1.8,1.2],[-0.3,1.1,1.3],lens=38,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['tears',1],[-2.8,-1.2,1.8],[0.6,2.8,1.1],lens=26,subj='waitress',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['crush',1],[2.6,0.2,1.4],[-0.4,1.8,1.2],lens=32,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['run',1],[-1.6,-2.0,1.1],[0.3,0.9,1.3],lens=40,subj='boy',lead=3,hold=0.15,travel=1.6),
  St(['faster',1],[2.0,-1.4,1.3],[-0.3,1.2,1.25],lens=36,subj='grandchild',lead=3,hold=0.15,travel=1.6,**C)]),
 dict(id='t_aftermath',place='aftermath',join_in='push',join_in_frames=4,stations=[
  St(['twenty-one',1],[-1.2,-2.4,1.2],[0.2,1.0,1.3],lens=38,subj='sergeant',lead=6,hold=0.15),
  St(['150',1],[-2.2,0.2,1.4],[0.7,1.9,1.2],lens=34,subj='farmer',lead=3,hold=0.15,travel=1.6),
  St(['injured',1],[2.4,-0.8,1.5],[-0.3,1.6,1.2],lens=32,subj='waitress',lead=3,hold=0.15,travel=1.6,**C),
  St(['bomb',1],[-2.4,-1.6,1.6],[0.5,2.2,1.2],lens=30,subj='interpreter',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['tomorrow',1],[1.4,-2.2,1.05],[-0.1,0.8,1.3],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('street',0,[('farmer',[0.0,0.7,0],1,'m:walk/A'),('waitress',[-0.9,1.6,0],-1,'m:walk/A'),
 ('boy',[1.1,1.9,0],-1,'m:idle/A'),('grandchild',[-1.7,2.6,0],1,'m:idle/A'),
 ('carrier_short',[2.0,3.2,0],-1,'m:idle/A'),('carrier_stocky',[-2.6,4.0,0],1,'m:idle/A')])
act('farmer',['wave',1],face='k:shocked'); act('waitress',['races',1],pose='m:walk/A',face='k:surprised')
act('boy',['lunchtime',1],face='k:standard'); act('grandchild',['crowded',1],face='k:surprised')
place_acts('tank',['above',1,-4],[('grandchild',[0.0,1.0,0],1,'m:idle/A'),('boy',[0.9,1.7,0],-1,'m:inspect/A'),
 ('farmer',[-1.6,2.6,0],1,'m:idle/B'),('carrier_tall',[2.2,3.4,0],-1,'m:idle/A'),
 ('carrier_stocky',[-2.8,3.8,0],1,'m:idle/A'),('waitress',[3.2,5.0,0],-1,'m:idle/B')])
act('grandchild',['leaks',1],pose='m:inspect/A',face='k:surprised')
act('boy',['buckets',1],pose='m:inspect/A',face='k:concentrate')
act('farmer',['steel',1],face='k:think'); act('carrier_tall',['tests',1],face='k:think')
place_acts('wave',['rivets',1,-4],[('farmer',[0.0,0.8,0],1,'m:walk/A'),('waitress',[-1.0,1.7,0],-1,'m:walk/A'),
 ('boy',[1.2,1.5,0],-1,'m:walk/A'),('grandchild',[-1.9,2.7,0],1,'m:walk/A'),
 ('carrier_short',[2.2,3.3,0],-1,'m:idle/A'),('carrier_tall',[-2.7,4.1,0],1,'m:idle/A'),
 ('sergeant',[3.4,5.2,0],-1,'m:idle/B')])
act('farmer',['rivets',1],face='k:shocked'); act('waitress',['tears',1],face='k:shocked')
act('carrier_tall',['crush',1],face='k:surprised'); act('boy',['run',1],pose='m:walk/A',face='k:shocked')
act('grandchild',['faster',1],face='k:shocked')
place_acts('aftermath',['twenty-one',1,-4],[('sergeant',[0.0,1.0,0],1,'m:idle/B'),('waitress',[0.9,1.8,0],-1,'m:idle/A'),
 ('farmer',[-1.7,2.7,0],1,'m:idle/A'),('interpreter',[2.3,3.5,0],-1,'m:inspect/A'),
 ('carrier_stocky',[-2.8,3.9,0],1,'m:idle/A'),('spy',[1.6,4.8,0],-1,'m:idle/B')])
act('sergeant',['die',1],face='k:think'); act('waitress',['injured',1],face='k:think')
act('interpreter',['bomb',1],pose='m:inspect/A',face='k:think')
act('spy',['tomorrow',1],pose='m:inspect/A',face='k:surprised'); act('spy',['win',1],face='k:standard')
SUBJ={'A 25-foot wave':'farmer','It is lunchtime':'boy','Above the street':'grandchild',
 'The tank leaks':'grandchild','Its steel is':'farmer','Then rivets pop':'farmer',
 'Thirteen thousand tons':'carrier_tall','People run':'boy','Twenty-one people':'sergeant',
 'The company blames':'interpreter','Tomorrow, Australia':'spy'}
sents=[]; i=0
for raw in open(os.path.join(EP,'script.txt'),encoding='utf-8'):
    line=raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+',line):
        nw=len(frag.split())
        if nw:
            who=next((v for k2,v in SUBJ.items() if frag.startswith(k2)),'farmer')
            sents.append(dict(text=frag.strip(),words=[i,i+nw-1],subject=who)); i+=nw
assert i==len(W),(i,len(W))
places={'street':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(letters=fr('races',1)),post=dict(dust=0.2)),
 'tank':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(darkness=fr('leaks',1)),post=dict(dust=0.2)),
 'wave':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('tears',1)),post=dict(dust=0.2)),
 'aftermath':dict(set='ghost',zone='cafe',light='day',backdrop=40,events=dict(mother=fr('tomorrow',1)),post=dict(dust=0.2))}
why='Opens mid-action on a syrup wave racing through Boston; closes teasing tomorrow emu war.'
film=dict(title='MOLASSES FLOOD — HOW CAN SYRUP KILL 21 PEOPLE',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Syrup wave event-first',why=why,
 signature='Frame 0 hero close-up low angle, push-in every shot, station per sentence.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('lou',1.78,2.9),('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('boy',1.55,2.6),('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.7,2.9),('interpreter',1.78,2.9),
   ('waitress',1.7,2.9),('grandchild',1.45,2.5),('old_lou',1.68,2.8))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['tears',1],amp=0.35)],
 fx=[dict(at=['wave',1],kind='glint',pos=[0.0,0.7,1.4]),
     dict(at=['tears',1],kind='spark',pos=[0.0,1.5,1.9]),
     dict(at=['tomorrow',1],kind='glint',pos=[1.6,4.8,1.6])],
 moods=[dict(at=['lunchtime',1],look='warm_up'),dict(at=['tears',1],look='cold_blue'),
  dict(at=['die',1],look='cold_blue'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_tank',kind='dissolve',frames=6,why=why),
        dict(take='t_wave',kind='dissolve',frames=6,why=why),
        dict(take='t_aftermath',kind='dissolve',frames=4,why=why)],
 tween=dict(ones=True,face_frames=0,move_blend=6),
 motion_polish=dict(enabled=True,head_follow=0.14,hand_follow=0.08,breath=0.55,breath_rate=2.15,auto_blink=True))
film['variants']=dict(enrich=dict(post=dict(ao=1.5,ao_r1=.5,ao_r2=3.0,shadow_follow=55,env=.2),set_detail=True))
json.dump(film,open(os.path.join(EP_DIR,'film.json'),'w'),indent=1,ensure_ascii=False)
def sf(st):
    at=st['at']; f=at if isinstance(at,int) else fr(at[0],at[1])+(at[2] if len(at)>2 else 0)
    return f-st.get('lead',0)
print('film.json written: end',END,'frames,',len(takes),'takes,',len(A),'acts,',len(sents),'sentences')
print('take starts:',[(t['id'],sf(t['stations'][0])) for t in takes]); print('spans:',SPANS)
starts=sorted(sf(s) for t in takes for s in t['stations'])
print('station gaps s:',[round((b-a)/30,2) for a,b in zip(starts,starts[1:]+[END])])

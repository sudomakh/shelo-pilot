"""Writes episodes/emu-war/film.json. 3 places: wheatfield/ambush/retreat.
Experiment ep24 hook B number-first, short ep (~29.6s): station per sentence
(+mid-line stations on long lines), wide/medium/close-up rotation,
camera_life push-in every shot, frame 0 hero emu + farmer close-up low angle."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-emu'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
B1 = fr('major', 1) - 7; B2 = fr('meredith', 2) - 7
SPANS = {'wheatfield':[0,B1],'ambush':[B1+1,B2],'retreat':[B2+1,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='farmer',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_wheat',place='wheatfield',stations=[
  St(0,[-0.7,-2.4,1.0],[0.15,0.9,1.2],lens=40,subj='farmer',framing='M',hold=0.15),
  St(['birds',1],[2.2,-0.9,1.35],[-0.2,1.6,1.15],lens=32,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C),
  St(['1932',1],[-2.6,-1.5,1.7],[0.6,2.6,1.1],lens=28,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['destroying',1],[2.6,0.2,1.45],[-0.5,2.2,1.2],lens=30,subj='spy',lead=3,hold=0.15,travel=1.6),
  St(['government',1],[1.7,-1.9,1.2],[-0.3,1.1,1.3],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_ambush',place='ambush',join_in='push',join_in_frames=6,stations=[
  St(['major',1],[-1.3,-2.7,0.95],[0.2,2.0,1.5],lens=30,subj='sergeant',framing='W',lead=6,hold=0.15),
  St(['bullets',1],[2.3,-0.7,1.4],[-0.3,1.4,1.25],lens=36,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['split',1],[-2.7,-1.1,1.75],[0.6,2.8,1.1],lens=26,subj='carrier_stocky',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['truck',1],[2.5,0.3,1.4],[-0.4,1.9,1.2],lens=32,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C)]),
 dict(id='t_retreat',place='retreat',join_in='push',join_in_frames=4,stations=[
  St(['meredith',2],[-1.1,-2.4,1.15],[0.2,1.1,1.3],lens=38,subj='sergeant',lead=6,hold=0.15),
  St(['tanks',1],[2.2,-1.0,1.4],[-0.3,1.5,1.25],lens=36,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['after',1],[-2.5,-1.5,1.6],[0.5,2.4,1.15],lens=28,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['humiliated',1],[1.9,-1.6,1.15],[-0.2,1.0,1.3],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['tomorrow',1],[1.4,-2.2,1.05],[-0.1,0.9,1.3],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('wheatfield',0,[('farmer',[-0.55,0.8,0],1,'m:walk/A'),('carrier_short',[1.15,1.7,0],-1,'m:idle/A'),
 ('spy',[-1.8,2.7,0],1,'m:idle/A'),('sergeant',[2.3,3.4,0],-1,'m:idle/B'),
 ('carrier_tall',[-2.7,4.1,0],1,'m:idle/A'),('carrier_stocky',[3.3,5.0,0],-1,'m:idle/A')])
act('farmer',['twenty',1],face='k:shocked'); act('carrier_short',['birds',1],face='k:surprised')
act('farmer',['destroying',1],face='k:think'); act('spy',['government',1],pose='m:inspect/A',face='k:standard')
place_acts('ambush',['major',1,-4],[('sergeant',[0.0,1.0,0],1,'m:idle/B'),('carrier_tall',[1.0,1.8,0],-1,'m:inspect/A'),
 ('carrier_stocky',[-1.6,2.6,0],1,'m:idle/A'),('carrier_short',[2.3,3.4,0],-1,'m:walk/A'),
 ('farmer',[-2.8,3.9,0],1,'m:idle/A'),('spy',[3.3,5.1,0],-1,'m:idle/B')])
act('sergeant',['major',1],face='k:standard'); act('carrier_tall',['bullets',1],face='k:concentrate')
act('carrier_stocky',['split',1],face='k:surprised'); act('carrier_short',['truck',1],pose='m:walk/A',face='k:shocked')
place_acts('retreat',['meredith',2,-4],[('sergeant',[0.0,1.0,0],1,'m:idle/B'),('carrier_tall',[1.0,1.9,0],-1,'m:idle/A'),
 ('spy',[-1.7,2.7,0],1,'m:inspect/A'),('farmer',[2.4,3.5,0],-1,'m:idle/A'),
 ('carrier_stocky',[-2.8,4.0,0],1,'m:idle/A'),('carrier_short',[1.7,4.9,0],-1,'m:idle/B')])
act('sergeant',['tanks',1],face='k:think'); act('spy',['after',1],face='k:think')
act('sergeant',['humiliated',1],face='k:think')
act('spy',['tomorrow',1],pose='m:inspect/A',face='k:surprised'); act('spy',['trial',1],face='k:standard')
SUBJ={'Twenty thousand':'farmer','It is 1932':'farmer','So the government':'spy',
 'Major Meredith':'sergeant','But the emus':'carrier_stocky','A gun mounted':'carrier_short',
 'Meredith says':'sergeant','After a month':'sergeant','Tomorrow, a dead':'spy'}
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
places={'wheatfield':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('birds',1)),post=dict(dust=0.2)),
 'ambush':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('split',1)),post=dict(dust=0.2)),
 'retreat':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(mother=fr('tomorrow',1)),post=dict(dust=0.2))}
why='Opens mid-action on twenty thousand emus beating an army; closes teasing a dead pope on trial.'
film=dict(title='EMU WAR - HOW DID 20000 BIRDS BEAT AN ARMY',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Emu number-first',why=why,
 signature='Frame 0 hero emu + farmer close-up low angle, push-in every shot, station per sentence.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.7,2.9))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['split',1],amp=0.35)],
 fx=[dict(at=['twenty',1],kind='glint',pos=[0.3,2.1,1.6]),
     dict(at=['bullets',1],kind='spark',pos=[0.0,2.2,1.4]),
     dict(at=['tomorrow',1],kind='glint',pos=[-1.7,2.7,1.6])],
 moods=[dict(at=['1932',1],look='warm_up'),dict(at=['split',1],look='cold_blue'),
  dict(at=['humiliated',1],look='cold_blue'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_ambush',kind='dissolve',frames=6,why=why),
        dict(take='t_retreat',kind='dissolve',frames=4,why=why)],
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

"""Writes episodes/cadaver-synod/film.json. 4 places: basilica/crypt/verdict/river.
Experiment ep25 hook C question-first (~37.9s): station per sentence
(+mid-line stations on long lines), wide/medium/close-up rotation,
camera_life push-in every shot, frame 0 corpse-on-throne close-up low angle."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-cadaver'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
B1 = fr('so', 1) - 7; B2 = fr('deacon', 1) - 7; B3 = fr('they', 2) - 7
SPANS = {'basilica':[0,B1],'crypt':[B1+1,B2],'verdict':[B2+1,B3],'river':[B3+1,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='farmer',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_basilica',place='basilica',stations=[
  St(0,[-0.7,-0.5,1.0],[0.15,2.55,1.35],lens=40,subj='farmer',framing='M',hold=0.15),
  St(['trial',1],[2.2,-0.6,1.3],[-0.4,1.8,1.3],lens=34,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['897',1],[-2.6,-1.4,1.7],[0.4,3.0,1.2],lens=27,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['hates',1],[1.7,-1.2,1.15],[-0.5,1.5,1.35],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_crypt',place='crypt',join_in='push',join_in_frames=6,stations=[
  St(['so',1],[-1.5,-1.6,1.1],[0.2,2.4,0.9],lens=32,subj='carrier_stocky',framing='W',lead=6,hold=0.15),
  St(['nine',1],[2.3,-0.5,1.35],[-0.2,2.2,1.0],lens=36,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['dress',1],[-2.5,-1.0,1.6],[0.5,2.8,1.15],lens=29,subj='carrier_tall',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['throne',1],[1.9,-1.3,1.1],[0.0,2.3,1.3],lens=38,subj='farmer',lead=3,hold=0.15,travel=1.6,**C)]),
 dict(id='t_verdict',place='verdict',join_in='push',join_in_frames=5,stations=[
  St(['deacon',1],[-1.9,-0.9,1.25],[0.3,2.7,1.3],lens=34,subj='spy',lead=6,hold=0.15,**C),
  St(['answers',1],[1.6,-0.7,1.2],[0.6,3.1,1.3],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['screams',1],[2.1,-1.0,1.2],[-0.6,1.7,1.35],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['corpse',2],[-0.8,-0.3,1.05],[0.15,2.6,1.4],lens=42,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['still',1],[2.4,-1.2,1.45],[-0.5,2.4,1.25],lens=32,subj='sergeant',lead=3,hold=0.15,travel=1.6),
  St(['guilty',1],[-2.7,-1.5,1.75],[0.5,3.2,1.15],lens=26,subj='sergeant',framing='W',lead=3,hold=0.15,travel=1.6)]),
 dict(id='t_river',place='river',join_in='push',join_in_frames=5,stations=[
  St(['they',2],[2.0,-0.8,1.25],[-0.2,2.2,1.25],lens=38,subj='farmer',lead=6,hold=0.15,**C),
  St(['throw',1],[-2.2,-0.9,1.35],[0.6,3.0,1.1],lens=34,subj='carrier_stocky',lead=3,hold=0.15,travel=1.6),
  St(['river',1],[-2.6,-1.4,1.65],[0.5,3.4,1.0],lens=27,subj='carrier_stocky',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['months',2],[1.8,-1.5,1.15],[-0.7,1.6,1.3],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['strangled',1],[-1.6,-1.3,1.1],[-1.2,1.8,1.35],lens=42,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['buried',1],[-1.8,-1.1,1.3],[0.2,2.6,1.25],lens=36,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['tomorrow',1],[1.5,-1.9,1.05],[-0.2,1.6,1.3],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('basilica',0,[('farmer',[0.15,2.55,0.36],1,'m:idle/A'),('sergeant',[-1.15,1.7,0],1,'m:inspect/A'),
 ('spy',[1.35,3.1,0],-1,'m:idle/A'),('carrier_tall',[-2.3,3.6,0],1,'m:idle/A'),
 ('carrier_stocky',[2.6,4.4,0],-1,'m:idle/B'),('carrier_short',[-1.9,5.2,0],1,'m:idle/A')])
act('farmer',['why',1],face='k:standard'); act('sergeant',['trial',1],face='k:concentrate')
act('sergeant',['hates',1],face='k:concentrate'); act('spy',['897',1],face='k:surprised')
place_acts('crypt',['so',1,-4],[('carrier_stocky',[-0.9,1.6,0],1,'m:inspect/A'),('farmer',[0.5,2.5,0.2],-1,'m:idle/A'),
 ('carrier_tall',[1.7,2.9,0],-1,'m:idle/A'),('sergeant',[-2.5,3.8,0],1,'m:idle/B'),
 ('spy',[2.8,4.6,0],-1,'m:idle/A'),('carrier_short',[-1.7,5.4,0],1,'m:walk/A')])
act('carrier_stocky',['digs',1],face='k:concentrate'); act('farmer',['nine',1],face='k:standard')
act('carrier_tall',['dress',1],pose='m:inspect/A',face='k:standard'); act('farmer',['throne',1],face='k:standard')
place_acts('verdict',['deacon',1,-4],[('farmer',[0.15,2.75,0.36],1,'m:idle/A'),('spy',[0.85,3.3,0],-1,'m:idle/A'),
 ('sergeant',[-1.3,1.9,0],1,'m:inspect/A'),('carrier_tall',[-2.5,3.9,0],1,'m:idle/A'),
 ('carrier_stocky',[2.7,4.5,0],-1,'m:idle/B'),('carrier_short',[1.9,5.6,0],-1,'m:idle/A')])
act('spy',['deacon',1],face='k:surprised'); act('sergeant',['screams',1],face='k:concentrate')
act('farmer',['corpse',2],face='k:standard'); act('sergeant',['guilty',1],face='k:standard')
act('carrier_tall',['guilty',1],face='k:shocked')
place_acts('river',['they',2,-4],[('farmer',[-0.4,2.3,0],1,'m:idle/A'),('carrier_stocky',[1.3,2.9,0],-1,'m:inspect/A'),
 ('sergeant',[-1.5,1.7,0],1,'m:idle/B'),('spy',[0.4,1.8,0],-1,'m:idle/A'),
 ('carrier_tall',[-2.6,4.2,0],1,'m:idle/A'),('carrier_short',[2.9,5.0,0],-1,'m:walk/A')])
act('farmer',['cut',1],face='k:standard'); act('carrier_stocky',['river',1],face='k:surprised')
act('sergeant',['months',2],face='k:think'); act('farmer',['buried',1],face='k:standard')
act('spy',['tomorrow',1],pose='m:inspect/A',face='k:surprised'); act('spy',['eight',1],face='k:standard')
SUBJ={'Why would':'farmer','It is 897':'sergeant','So he digs':'carrier_stocky',
 'They dress':'farmer','A deacon hides':'spy','Stephen screams':'sergeant',
 'The corpse says':'farmer','Still, the court':'sergeant','They cut off':'farmer',
 'Months later':'sergeant','And Formosus':'farmer','Tomorrow, a flood':'spy'}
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
places={'basilica':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('trial',1)),post=dict(dust=0.2)),
 'crypt':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('digs',1)),post=dict(dust=0.2)),
 'verdict':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(mother=fr('guilty',1)),post=dict(dust=0.2)),
 'river':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('river',1)),post=dict(dust=0.2))}
why='Opens mid-trial on a corpse propped on a throne; closes teasing a flood of beer.'
film=dict(title='CADAVER SYNOD - WHY WAS A DEAD POPE PUT ON TRIAL',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Cadaver question-first',why=why,
 signature='Frame 0 corpse on throne close-up low angle, push-in every shot, station per sentence.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.7,2.9))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['guilty',1],amp=0.35)],
 fx=[dict(at=['why',1],kind='glint',pos=[0.15,2.6,1.9]),
     dict(at=['guilty',1],kind='spark',pos=[0.0,2.6,1.7]),
     dict(at=['tomorrow',1],kind='glint',pos=[0.4,1.8,1.6])],
 moods=[dict(at=['897',1],look='warm_up'),dict(at=['screams',1],look='cold_blue'),
  dict(at=['months',2],look='cold_blue'),dict(at=['buried',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_crypt',kind='dissolve',frames=6,why=why),
        dict(take='t_verdict',kind='dissolve',frames=5,why=why),
        dict(take='t_river',kind='dissolve',frames=5,why=why)],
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

"""Writes episodes/mary-toft/film.json. 3 places: cottage/london/street.
Experiment ep27 hook B number-first (~36.8s): station per sentence
(+mid-line), wide/medium/close-up rotation, camera_life push-in every
shot, frame 0 Mary + hero rabbit on table low angle."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-toft'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
B1 = fr('writes', 1) - 7; B2 = fr('walks', 1) - 7
SPANS = {'cottage':[0,B1],'london':[B1+1,B2],'street':[B2+1,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='spy',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_cottage',place='cottage',stations=[
  St(0,[-0.7,-0.5,1.0],[0.1,2.5,1.25],lens=38,subj='spy',framing='M',hold=0.15),
  St(['woman',1],[1.9,-0.7,1.25],[-0.2,2.4,1.25],lens=36,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['england',1],[-2.5,-1.4,1.7],[0.4,3.4,1.2],lens=27,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['1726',1],[2.4,-1.3,1.55],[-0.5,3.1,1.2],lens=29,subj='carrier_short',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['claims',1],[-1.7,-0.8,1.15],[0.2,2.4,1.3],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['rabbits',1],[1.7,-0.9,1.2],[-0.4,2.5,1.25],lens=38,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['howard',1],[-2.2,-1.2,1.45],[0.5,3.2,1.15],lens=30,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['another',1],[1.6,-0.8,1.15],[-0.3,2.3,1.3],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_london',place='london',join_in='push',join_in_frames=6,stations=[
  St(['writes',1],[-2.4,-1.4,1.65],[0.4,3.5,1.15],lens=27,subj='farmer',framing='W',lead=6,hold=0.15),
  St(['king',1],[2.0,-1.0,1.3],[-0.4,2.7,1.25],lens=34,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['examines',1],[-1.8,-0.8,1.15],[0.2,2.5,1.3],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['believes',1],[1.7,-0.9,1.2],[-0.4,2.5,1.3],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['fraud',1],[-1.6,-0.8,1.15],[0.3,2.4,1.3],lens=40,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['watch',1],[2.3,-1.3,1.55],[-0.5,3.2,1.15],lens=29,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['stop',1],[-1.7,-0.8,1.15],[0.2,2.4,1.3],lens=40,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['december',1],[1.8,-1.0,1.25],[-0.4,2.6,1.25],lens=36,subj='spy',lead=3,hold=0.15,travel=1.6),
  St(['confesses',1],[-1.6,-0.8,1.15],[0.3,2.4,1.3],lens=42,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['planted',1],[1.7,-0.9,1.2],[-0.4,2.5,1.25],lens=38,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_street',place='street',join_in='push',join_in_frames=5,stations=[
  St(['walks',1],[-2.4,-1.4,1.65],[0.4,3.5,1.15],lens=27,subj='spy',framing='W',lead=6,hold=0.15),
  St(['doctors',1],[1.8,-0.9,1.2],[-0.4,2.5,1.3],lens=38,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['tomorrow',1],[-1.7,-0.9,1.15],[0.2,2.4,1.3],lens=40,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C),
  St(['pig',1],[1.6,-0.8,1.1],[-0.3,2.3,1.3],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('cottage',0,[('spy',[-0.75,2.1,0],1,'m:idle/A'),('farmer',[1.15,2.5,0],-1,'m:inspect/A'),
 ('carrier_short',[-2.1,3.6,0],1,'m:idle/A'),('carrier_stocky',[2.6,4.4,0],-1,'m:idle/B'),
 ('sergeant',[-1.3,5.2,0],1,'m:idle/A'),('carrier_tall',[1.0,5.8,0],-1,'m:walk/A')])
act('farmer',['woman',1],face='k:shocked'); act('spy',['england',1],face='k:surprised')
act('farmer',['rabbits',1],face='k:shocked'); act('spy',['claims',1],face='k:standard')
place_acts('london',['writes',1,-4],[('spy',[0.15,2.9,0],1,'m:idle/A'),('sergeant',[-1.25,2.3,0],1,'m:inspect/A'),
 ('carrier_tall',[1.45,2.6,0],-1,'m:idle/A'),('farmer',[-2.7,4.2,0],1,'m:idle/A'),
 ('carrier_stocky',[2.8,4.8,0],-1,'m:idle/B'),('carrier_short',[-1.8,5.6,0],1,'m:idle/A')])
act('sergeant',['believes',1],face='k:surprised'); act('carrier_tall',['fraud',1],face='k:concentrate')
act('spy',['stop',1],face='k:shocked'); act('spy',['confesses',1],face='k:standard')
act('carrier_tall',['planted',1],face='k:standard')
place_acts('street',['walks',1,-4],[('spy',[-0.4,2.4,0],1,'m:walk/A'),('sergeant',[1.5,3.0,0],-1,'m:idle/A'),
 ('carrier_short',[-1.8,3.4,0],1,'m:inspect/A'),('farmer',[2.6,4.6,0],-1,'m:idle/A'),
 ('carrier_tall',[-2.8,5.0,0],1,'m:idle/A'),('carrier_stocky',[0.9,5.8,0],-1,'m:idle/B')])
act('sergeant',['doctors',1],face='k:shocked')
act('carrier_short',['tomorrow',1],pose='m:inspect/A',face='k:surprised')
act('spy',['pig',1],face='k:surprised')
SUBJ={'Seventeen rabbits':'spy','One woman':'spy','England loses':'spy',
 'It is 1726':'carrier_short','Mary Toft':'spy','Local surgeon':'farmer',
 'He writes':'farmer',"The king's own":'sergeant','But another':'carrier_tall',
 'In London':'spy','On December':'spy','The rabbits were':'carrier_tall',
 'She walks':'spy','Tomorrow, one':'carrier_short'}
sents=[]; i=0
for raw in open(os.path.join(EP,'script.txt'),encoding='utf-8'):
    line=raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+',line):
        nw=len(frag.split())
        if nw:
            who=next((v for k2,v in SUBJ.items() if frag.startswith(k2)),'spy')
            sents.append(dict(text=frag.strip(),words=[i,i+nw-1],subject=who)); i+=nw
assert i==len(W),(i,len(W))
places={'cottage':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('rabbits',1)),post=dict(dust=0.2)),
 'london':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(mother=fr('believes',1)),post=dict(dust=0.2)),
 'street':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('doctors',1)),post=dict(dust=0.2))}
why='Opens on seventeen rabbits claimed; closes teasing one dead pig nearly starting a war.'
film=dict(title='MARY TOFT - HOW DID SHE BIRTH 17 RABBITS',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Mary Toft number-first',why=why,
 signature='Frame 0 Mary + hero rabbit on table low angle, push-in every shot, station per sentence.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.65,2.9))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['confesses',1],amp=0.3)],
 fx=[dict(at=['seventeen',1],kind='glint',pos=[0.1,2.6,1.6]),
     dict(at=['believes',1],kind='spark',pos=[-1.2,2.4,1.7]),
     dict(at=['tomorrow',1],kind='glint',pos=[-1.8,3.4,1.6])],
 moods=[dict(at=['1726',1],look='warm_up'),dict(at=['fraud',1],look='cold_blue'),
  dict(at=['confesses',1],look='cold_blue'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_london',kind='dissolve',frames=6,why=why),
        dict(take='t_street',kind='dissolve',frames=5,why=why)],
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

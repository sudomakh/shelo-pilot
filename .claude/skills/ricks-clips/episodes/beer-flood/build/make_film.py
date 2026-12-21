"""Writes episodes/beer-flood/film.json. 3 places: brewery/street/court.
Experiment ep26 hook A event-first, short slot (~31.1s): station per
sentence (+mid-line), wide/medium/close-up rotation, camera_life push-in
every shot, frame 0 giant vat + clerk close-up low angle, splash at 0.2s."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-beer'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
B1 = fr('over', 1) - 7; B2 = fr('but', 1) - 7
SPANS = {'brewery':[0,B1],'street':[B1+1,B2],'court':[B2+1,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='farmer',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_brewery',place='brewery',stations=[
  St(0,[-0.8,-0.6,1.0],[0.2,2.9,1.5],lens=38,subj='farmer',framing='M',hold=0.15),
  St(['smashed',1],[2.2,-0.7,1.3],[-0.3,2.2,1.3],lens=34,subj='carrier_stocky',lead=3,hold=0.15,travel=1.6,**C),
  St(['1814',1],[-2.7,-1.5,1.8],[0.5,3.6,1.4],lens=26,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['road',1],[2.5,-1.4,1.6],[-0.6,3.2,1.3],lens=29,subj='sergeant',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['giant',1],[1.8,-1.1,1.1],[-0.2,2.6,1.7],lens=40,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['bursts',1],[-1.6,-0.8,1.15],[0.3,2.8,1.5],lens=42,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['blast',1],[2.4,-1.3,1.5],[-0.5,2.8,1.2],lens=30,subj='carrier_tall',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['next',1],[-2.3,-1.0,1.35],[0.6,3.2,1.4],lens=33,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_street',place='street',join_in='push',join_in_frames=6,stations=[
  St(['over',1],[-2.6,-1.5,1.75],[0.5,3.6,1.1],lens=26,subj='carrier_stocky',framing='W',lead=6,hold=0.15),
  St(['crush',1],[2.0,-0.9,1.25],[-0.4,2.4,1.2],lens=36,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['eight',1],[-1.7,-0.8,1.15],[0.2,2.3,1.3],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['women',1],[1.7,-1.2,1.3],[-0.6,2.6,1.2],lens=34,subj='carrier_short',lead=3,hold=0.15,travel=1.6),
  St(['families',1],[-2.5,-1.4,1.65],[0.5,3.4,1.1],lens=27,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['nowhere',1],[1.9,-0.9,1.2],[-0.3,2.5,1.3],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C)]),
 dict(id='t_court',place='court',join_in='push',join_in_frames=5,stations=[
  St(['but',1],[-1.9,-1.0,1.3],[0.3,2.9,1.3],lens=34,subj='sergeant',lead=6,hold=0.15,**C),
  St(['act',1],[1.8,-0.9,1.2],[-0.4,2.4,1.35],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['pays',1],[-2.6,-1.5,1.7],[0.5,3.5,1.15],lens=27,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['nothing',1],[1.6,-0.8,1.15],[-0.5,2.2,1.3],lens=40,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['refund',1],[-1.8,-1.1,1.3],[0.4,2.9,1.25],lens=35,subj='sergeant',lead=3,hold=0.15,travel=1.6),
  St(['tomorrow',1],[1.5,-1.0,1.1],[-0.3,2.3,1.3],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('brewery',0,[('farmer',[-0.55,1.9,0],1,'m:inspect/A'),('sergeant',[1.5,2.6,0],-1,'m:idle/A'),
 ('spy',[-2.0,3.4,0],1,'m:idle/A'),('carrier_tall',[2.7,4.2,0],-1,'m:idle/A'),
 ('carrier_stocky',[-1.2,2.8,0],1,'m:idle/B'),('carrier_short',[0.9,5.0,0],-1,'m:walk/A')])
act('farmer',['wave',1],face='k:shocked'); act('carrier_stocky',['smashed',1],face='k:shocked')
act('farmer',['bursts',1],face='k:shocked'); act('sergeant',['next',1],face='k:concentrate')
place_acts('street',['over',1,-4],[('spy',[-0.4,2.3,0],1,'m:idle/A'),('carrier_stocky',[1.3,2.9,0],-1,'m:inspect/A'),
 ('carrier_short',[-1.6,3.2,0],1,'m:idle/B'),('farmer',[2.5,4.4,0],-1,'m:idle/A'),
 ('sergeant',[-2.7,4.8,0],1,'m:idle/A'),('carrier_tall',[0.8,5.6,0],-1,'m:walk/A')])
act('spy',['crush',1],face='k:shocked'); act('spy',['eight',1],face='k:surprised')
act('carrier_short',['women',1],face='k:shocked'); act('spy',['nowhere',1],face='k:shocked')
place_acts('court',['but',1,-4],[('sergeant',[0.15,2.9,0.36],1,'m:idle/A'),('farmer',[-1.3,2.0,0],1,'m:inspect/A'),
 ('spy',[1.4,2.4,0],-1,'m:idle/A'),('carrier_tall',[-2.6,4.0,0],1,'m:idle/A'),
 ('carrier_stocky',[2.7,4.6,0],-1,'m:idle/B'),('carrier_short',[-1.8,5.4,0],1,'m:idle/A')])
act('sergeant',['act',1],face='k:standard'); act('farmer',['nothing',1],face='k:shocked')
act('sergeant',['refund',1],face='k:standard')
act('spy',['tomorrow',1],pose='m:inspect/A',face='k:surprised'); act('spy',['rabbits',1],face='k:standard')
SUBJ={'A fifteen-foot':'farmer','It is 1814':'farmer','A giant wooden':'farmer',
 'The blast knocks':'carrier_tall','Over a million':'carrier_stocky','Eight people':'spy',
 'Families in':'spy','But the court':'sergeant','The brewery pays':'farmer',
 'Tomorrow, a woman':'spy'}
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
places={'brewery':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('bursts',1)),post=dict(dust=0.2)),
 'street':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('crush',1)),post=dict(dust=0.2)),
 'court':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(mother=fr('act',1)),post=dict(dust=0.2))}
why='Opens on the beer wave hitting; closes teasing a woman giving birth to rabbits.'
film=dict(title='LONDON BEER FLOOD - HOW DID BEER KILL EIGHT PEOPLE',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Beer flood event-first',why=why,
 signature='Frame 0 giant vat + shocked clerk low angle, push-in every shot, station per sentence.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.7,2.9))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['bursts',1],amp=0.35)],
 fx=[dict(at=['wave',1],kind='glint',pos=[0.2,3.0,2.2]),
     dict(at=['bursts',1],kind='spark',pos=[0.2,3.2,1.8]),
     dict(at=['tomorrow',1],kind='glint',pos=[1.4,2.4,1.6])],
 moods=[dict(at=['1814',1],look='warm_up'),dict(at=['eight',1],look='cold_blue'),
  dict(at=['act',1],look='cold_blue'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_street',kind='dissolve',frames=6,why=why),
        dict(take='t_court',kind='dissolve',frames=5,why=why)],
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

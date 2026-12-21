"""Writes episodes/pig-war/film.json. Ep28 hook C question-first short (~33.7s):
station per sentence, W/M/C rotation, push-in every shot, frame 0 hero pig
in potato patch + Cutlar low angle."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-pig'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
B1 = fr('britain', 1) - 7; B2 = fr('both', 1) - 7
SPANS = {'patch':[0,B1],'shore':[B1+1,B2],'camp':[B2+1,END-1]}
print('spans:', SPANS, 'END', END)
C = dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='farmer',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_patch',place='patch',stations=[
  St(0,[-0.7,-0.5,1.0],[0.1,2.6,1.1],lens=38,subj='farmer',framing='M',hold=0.15),
  St(['dead',1],[1.9,-0.7,1.2],[-0.2,2.5,1.1],lens=36,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['1859',1],[-2.5,-1.4,1.7],[0.4,3.4,1.1],lens=27,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['cutlar',1],[2.4,-1.3,1.5],[-0.5,3.1,1.1],lens=29,subj='farmer',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['potatoes',1],[-1.7,-0.8,1.1],[0.2,2.6,1.0],lens=40,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['shoots',1],[1.7,-0.9,1.15],[-0.4,2.6,1.1],lens=38,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['belongs',1],[-1.8,-0.9,1.2],[0.3,2.8,1.2],lens=38,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_shore',place='shore',join_in='push',join_in_frames=6,stations=[
  St(['britain',1],[-2.4,-1.4,1.65],[0.4,3.5,1.1],lens=27,subj='carrier_tall',framing='W',lead=6,hold=0.15),
  St(['arrest',1],[2.0,-1.0,1.3],[-0.4,2.7,1.2],lens=34,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['soldiers',1],[-1.8,-0.8,1.15],[0.2,2.6,1.25],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['pickett',1],[1.7,-0.9,1.2],[-0.4,2.6,1.25],lens=38,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['refuses',1],[-1.6,-0.8,1.15],[0.3,2.5,1.25],lens=40,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['warships',1],[2.3,-1.3,1.55],[-0.5,3.4,1.2],lens=29,subj='carrier_stocky',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['461',1],[-1.9,-1.0,1.3],[0.3,3.0,1.2],lens=34,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_camp',place='camp',join_in='push',join_in_frames=5,stations=[
  St(['both',1],[-2.4,-1.4,1.65],[0.4,3.5,1.1],lens=27,subj='sergeant',framing='W',lead=6,hold=0.15),
  St(['order',1],[1.8,-0.9,1.2],[-0.4,2.7,1.2],lens=38,subj='sergeant',lead=3,hold=0.15,travel=1.6,**C),
  St(['fire',1],[-1.7,-0.9,1.15],[0.2,2.6,1.2],lens=40,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['twelve',1],[2.3,-1.3,1.55],[-0.5,3.3,1.1],lens=29,subj='spy',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['share',1],[-1.8,-0.9,1.2],[0.3,2.7,1.2],lens=38,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C),
  St(['casualty',1],[1.7,-0.9,1.15],[-0.5,2.5,1.0],lens=40,subj='farmer',lead=3,hold=0.15,travel=1.6,**C),
  St(['tomorrow',1],[-1.7,-0.9,1.15],[0.2,2.6,1.2],lens=40,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C),
  St(['laugh',1],[1.6,-0.8,1.1],[-0.3,2.5,1.2],lens=40,subj='spy',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('patch',0,[('farmer',[-1.15,2.2,0],1,'m:inspect/A'),('spy',[1.35,2.6,0],-1,'m:idle/A'),
 ('carrier_short',[-2.2,3.8,0],1,'m:idle/A'),('carrier_stocky',[2.7,4.6,0],-1,'m:idle/B'),
 ('sergeant',[-1.4,5.4,0],1,'m:idle/A'),('carrier_tall',[1.2,6.0,0],-1,'m:walk/A')])
act('farmer',['dead',1],face='k:shocked'); act('spy',['war',1],face='k:surprised')
act('farmer',['potatoes',1],face='k:concentrate'); act('carrier_tall',['belongs',1],face='k:shocked')
place_acts('shore',['britain',1,-4],[('carrier_tall',[-1.25,2.5,0],1,'m:inspect/A'),('sergeant',[1.3,2.7,0],-1,'m:idle/A'),
 ('farmer',[-2.7,4.2,0],1,'m:idle/A'),('carrier_stocky',[2.8,4.6,0],-1,'m:idle/B'),
 ('spy',[-0.2,4.9,0],1,'m:idle/A'),('carrier_short',[-1.9,5.8,0],1,'m:idle/A')])
act('sergeant',['refuses',1],face='k:concentrate'); act('carrier_stocky',['warships',1],face='k:surprised')
place_acts('camp',['both',1,-4],[('sergeant',[-1.3,2.6,0],1,'m:inspect/A'),('carrier_tall',[1.45,2.8,0],-1,'m:idle/A'),
 ('farmer',[-2.6,3.9,0],1,'m:idle/A'),('spy',[2.7,4.3,0],-1,'m:idle/A'),
 ('carrier_short',[-0.9,5.2,0],1,'m:idle/A'),('carrier_stocky',[1.1,5.6,0],-1,'m:idle/B')])
act('sergeant',['order',1],face='k:concentrate'); act('carrier_tall',['fire',1],face='k:standard')
act('farmer',['casualty',1],face='k:surprised'); act('spy',['laugh',1],face='k:surprised')
SUBJ={'Why would':'farmer','It is 1859':'spy','Farmer Lyman':'farmer',
 'He shoots':'farmer','It belongs':'carrier_tall','Britain threatens':'carrier_tall',
 'America sends':'sergeant','Captain Pickett':'sergeant','Five British':'carrier_stocky',
 'Both sides':'sergeant','For twelve':'spy','The only':'farmer','Tomorrow, a':'carrier_short'}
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
places={'patch':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(letters=fr('potatoes',1)),post=dict(dust=0.2)),
 'shore':dict(set='ghost',zone='camp',light='day',backdrop=40,events=dict(mother=fr('lands',1)),post=dict(dust=0.2)),
 'camp':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('order',1)),post=dict(dust=0.2))}
why='Opens asking why one dead pig nearly started a war; closes teasing a laugh spreading to a thousand people.'
film=dict(title='PIG WAR - WHY WOULD ONE DEAD PIG NEARLY START A WAR',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Pig War question-first',why=why,
 signature='Frame 0 hero pig in potato patch + Cutlar low angle, push-in every shot, station per sentence, asset-pack backgrounds.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.65,2.9))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['shoots',1],amp=0.3)],
 fx=[dict(at=['why',1],kind='glint',pos=[0.1,2.7,1.4]),
     dict(at=['warships',1],kind='spark',pos=[-2.4,4.0,1.7]),
     dict(at=['tomorrow',1],kind='glint',pos=[-1.0,3.4,1.6])],
 moods=[dict(at=['1859',1],look='warm_up'),dict(at=['arrest',1],look='cold_blue'),
  dict(at=['order',1],look='cold_blue'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_shore',kind='dissolve',frames=6,why=why),
        dict(take='t_camp',kind='dissolve',frames=5,why=why)],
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

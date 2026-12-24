"""Ep31 Battle of LA film.json. Hook C question-first, normal length,
station per sentence, push-in every shot, frame 0 hero gunner night street."""
import json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); EP_DIR=os.path.dirname(HERE)
EP='/home/hatch/workspace/tales-in-sticks/ep-la'
W=json.load(open(os.path.join(EP,'words.json')))
k=lambda w: re.sub(r"^[ .,?!\";:-]+|[ .,?!\";:-]+$","",w).lower()
def fr(word,n=1): return round([x for x in W if k(x['w'])==word][n-1]['s']*30)
END=round((W[-1]['e']+0.9)*30); B1=fr('searchlights',1)-7; B2=fr('dawn',1)-7
SPANS={'street':[0,B1],'battery':[B1+1,B2],'dawn':[B2+1,END-1]}
print('spans:',SPANS,'END',END)
C=dict(dof=0.35)
def St(at,pos,aim,lens=35,subj='spy',framing='M',**o):
    return dict(at=at,pos=pos,aim=aim,lens=lens,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_street',place='street',stations=[
  St(0,[-0.7,-0.5,1.0],[0.1,2.6,1.1],lens=38,subj='spy',framing='M',hold=0.15),
  St(['1,400',1],[1.9,-0.7,1.2],[-0.2,2.5,1.1],lens=36,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['empty',1],[-1.7,-0.8,1.1],[0.2,2.6,1.0],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['february',1],[-2.5,-1.4,1.7],[0.4,3.4,1.1],lens=27,subj='carrier_short',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['attack',1],[2.2,-1.2,1.45],[-0.5,3.2,1.15],lens=31,subj='carrier_tall',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['pearl',1],[1.7,-0.9,1.15],[-0.4,2.6,1.25],lens=38,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['sirens',1],[-1.8,-0.9,1.2],[0.3,2.8,1.2],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['dark',1],[-1.6,-0.8,1.15],[0.3,2.5,1.25],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_battery',place='battery',join_in='push',join_in_frames=6,stations=[
  St(['searchlights',1],[-2.4,-1.4,1.65],[0.4,3.5,1.1],lens=27,subj='spy',framing='W',lead=6,hold=0.15),
  St(['shape',1],[2.0,-1.0,1.3],[-0.4,2.7,1.2],lens=34,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['guns',1],[-1.8,-0.8,1.15],[0.2,2.6,1.25],lens=40,subj='carrier_tall',lead=3,hold=0.15,travel=1.6,**C),
  St(['fire',1],[-2.3,-1.3,1.55],[0.4,3.3,1.1],lens=29,subj='carrier_short',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['hour',1],[1.7,-0.9,1.15],[-0.4,2.6,1.25],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['rooftops',1],[-1.9,-1.0,1.3],[0.3,3.0,1.2],lens=34,subj='waitress',lead=3,hold=0.15,travel=1.6,**C),
  St(['battle',1],[-1.6,-0.8,1.15],[0.3,2.5,1.25],lens=40,subj='grandchild',lead=3,hold=0.15,travel=1.6,**C),
  St(['planes',1],[1.8,-0.9,1.2],[-0.4,2.7,1.2],lens=38,subj='spy',lead=3,hold=0.15,travel=1.6,**C)],join_out='push'),
 dict(id='t_dawn',place='dawn',join_in='push',join_in_frames=5,stations=[
  St(['dawn',1],[-2.4,-1.4,1.65],[0.4,3.5,1.1],lens=27,subj='waitress',framing='W',lead=6,hold=0.15),
  St(['wreckage',1],[1.8,-0.9,1.2],[-0.4,2.7,1.2],lens=38,subj='waitress',lead=3,hold=0.15,travel=1.6,**C),
  St(['invaders',1],[-1.7,-0.9,1.15],[0.2,2.6,1.2],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['navy',1],[1.7,-0.9,1.15],[-0.4,2.6,1.25],lens=38,subj='interpreter',lead=3,hold=0.15,travel=1.6,**C),
  St(['alarm',1],[-2.3,-1.3,1.55],[0.4,3.3,1.1],lens=29,subj='interpreter',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['five',1],[1.8,-0.9,1.2],[-0.4,2.7,1.2],lens=38,subj='carrier_short',lead=3,hold=0.15,travel=1.6,**C),
  St(['attacks',1],[-1.8,-0.9,1.2],[0.3,2.7,1.2],lens=38,subj='grandchild',lead=3,hold=0.15,travel=1.6,**C),
  St(['fought',1],[1.6,-0.8,1.1],[-0.3,2.5,1.2],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['won',1],[-1.6,-0.8,1.15],[0.3,2.5,1.25],lens=40,subj='spy',lead=3,hold=0.15,travel=1.6,**C),
  St(['tomorrow',1],[2.3,-1.3,1.55],[-0.5,3.3,1.1],lens=29,subj='grandchild',framing='W',lead=3,hold=0.15,travel=1.6),
  St(['jungle',1],[-1.8,-0.9,1.2],[0.3,2.7,1.2],lens=38,subj='waitress',lead=3,hold=0.3,travel=1.6,**C)])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place,at,rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('street',0,[('spy',[-0.6,2.3,0],1,'m:inspect/A'),('waitress',[1.2,2.6,0],-1,'m:idle/A'),
 ('grandchild',[-1.9,3.6,0],1,'m:idle/A'),('carrier_short',[2.3,4.4,0],-1,'m:idle/B'),
 ('carrier_tall',[-1.2,5.2,0],1,'m:idle/A'),('interpreter',[1.0,5.8,0],-1,'m:walk/A')])
act('spy',['sirens',1],face='k:shocked'); act('spy',['dark',1],face='k:concentrate')
place_acts('battery',['searchlights',1,-4],[('spy',[-1.1,2.5,0],1,'m:inspect/A'),('waitress',[1.2,2.7,0],-1,'m:idle/A'),
 ('grandchild',[-2.4,4.0,0],1,'m:idle/A'),('carrier_short',[2.5,4.4,0],-1,'m:idle/B'),
 ('carrier_tall',[-0.2,4.9,0],1,'m:idle/A'),('interpreter',[-1.7,5.6,0],1,'m:idle/A')])
act('spy',['fire',1],face='k:shocked'); act('grandchild',['battle',1],face='k:surprised')
place_acts('dawn',['dawn',1,-4],[('spy',[-1.2,2.6,0],1,'m:inspect/A'),('waitress',[1.35,2.8,0],-1,'m:idle/A'),
 ('grandchild',[-2.4,3.9,0],1,'m:idle/A'),('carrier_short',[2.5,4.2,0],-1,'m:idle/A'),
 ('carrier_tall',[-0.8,5.0,0],1,'m:idle/A'),('interpreter',[1.0,5.4,0],-1,'m:idle/B')])
act('waitress',['wreckage',1],face='k:surprised'); act('spy',['won',1],face='k:concentrate')
act('grandchild',['tomorrow',1],face='k:surprised')
SUBJ={'Why did':'spy','In February':'carrier_short','Pearl Harbor':'carrier_tall',
 'Sirens scream':'spy','The whole':'spy','Searchlights sweep':'spy',
 'Anti-aircraft guns':'carrier_tall','For an hour':'spy',
 'People watch':'grandchild','By dawn':'waitress','No wreckage':'waitress',
 'No invaders':'spy','The Navy':'interpreter','Five civilians':'carrier_short',
 'Los Angeles':'spy','Tomorrow':'grandchild'}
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
places={'street':dict(set='ghost',zone='road',light='night',backdrop=40,events=dict(letters=fr('sirens',1)),post=dict(dust=0.2)),
 'battery':dict(set='ghost',zone='camp',light='night',backdrop=40,events=dict(mother=fr('fire',1)),post=dict(dust=0.2)),
 'dawn':dict(set='ghost',zone='road',light='day',backdrop=40,events=dict(argues=fr('won',1)),post=dict(dust=0.2))}
why='Opens on a gunner under searchlights in a blacked-out street; closes teasing a girl falling into the jungle.'
film=dict(title='BATTLE OF LOS ANGELES - 1400 SHELLS AT NOTHING',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='LA question-first',why=why,
 signature='Frame 0 hero gunner night street, push-in every shot, station per sentence, asset-pack night backgrounds.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('spy',1.6,2.9),('waitress',1.6,2.9),('grandchild',1.25,2.6),
   ('carrier_short',1.7,2.8),('interpreter',1.75,2.8),('carrier_tall',1.9,3.0))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['fire',1],amp=0.3)],
 fx=[dict(at=['1,400',1],kind='glint',pos=[-0.4,2.6,1.4]),
     dict(at=['fire',1],kind='spark',pos=[-2.2,3.8,1.7]),
     dict(at=['tomorrow',1],kind='glint',pos=[-1.0,3.4,1.6])],
 moods=[dict(at=['february',1],look='cold_blue'),dict(at=['searchlights',1],look='cold_blue'),
  dict(at=['dawn',1],look='warm_up'),dict(at=['tomorrow',1],look='warm_up')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0016),
 joins=[dict(take='t_battery',kind='dissolve',frames=6,why=why),
        dict(take='t_dawn',kind='dissolve',frames=5,why=why)],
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

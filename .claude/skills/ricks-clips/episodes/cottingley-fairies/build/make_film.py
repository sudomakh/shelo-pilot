"""Writes episodes/cottingley-fairies/film.json. 4 places: stream/house/study/garden.
Cast: grandchild=Frances, boy=Elsie, farmer=Arthur Wright, interpreter=Conan Doyle,
sergeant=Edward Gardner, spy=older Frances, old_lou=older Elsie, waitress=Polly Wright."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-cottingley'
W = json.load(open(os.path.join(EP, 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n-1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
SPANS = {'stream':[0,608],'house':[609,822],'study':[823,1043],'garden':[1044,END-1]}
print('spans:', SPANS, 'END', END)
W_LENS, W_LIFT = 40, 0.35; C = dict(dof=0.35)
def St(at,pos,aim,lens=None,subj='grandchild',framing='W',**o):
    if framing=='W' and lens is None: lens=W_LENS; aim=[aim[0],aim[1],aim[2]+W_LIFT]
    return dict(at=at,pos=pos,aim=aim,lens=lens or 24,subject=subj,framing=framing,**o)
takes=[
 dict(id='t_stream',place='stream',stations=[
  St(0,[-1.2,-1.6,1.7],[1.2,3.8,1.3],lens=40,subj='grandchild',hold=0.3),
  St(['july',1],[1.8,-0.6,1.5],[-0.3,0.5,1.25],lens=35,framing='M',subj='boy',lead=3,hold=0.3,travel=0.8,**C),
  St(['stream',1],[-2.2,0.8,1.5],[1.0,1.8,1.3],lens=35,framing='M',subj='grandchild',lead=3,hold=0.2,travel=0.9),
  St(['plate',1],[2.5,0.5,1.5],[0.5,3.0,1.2],lens=30,framing='M',subj='boy',lead=3,hold=0.2,travel=0.9,**C)],join_out='push'),
 dict(id='t_house',place='house',join_in='push',join_in_frames=6,stations=[
  St(['father',2],[-1.2,-2.4,1.4],[1.4,4.2,1.3],lens=40,subj='farmer',lead=9,hold=0.3),
  St(['cardboard',1],[2.5,0.5,1.5],[0.5,3.0,1.2],lens=30,framing='M',subj='farmer',lead=3,hold=0.2,travel=0.9),
  St(['doyle',1],[-3.0,-3.0,2.5],[0.5,4.5,1.0],lens=24,framing='P',subj='interpreter',lead=6,hold=0.3,travel=0.8,drift=[0.12,0.08,0.0])]),
 dict(id='t_study',place='study',join_in='push',join_in_frames=6,stations=[
  St(['creator',1],[-1.2,-1.6,1.7],[1.2,3.8,1.3],lens=40,subj='interpreter',lead=9,hold=0.3),
  St(['publishes',1],[2.5,0.5,1.5],[0.5,3.0,1.2],lens=30,framing='M',subj='interpreter',lead=3,hold=0.2,travel=0.9,**C),
  St(['world',1],[3.0,-1.0,1.8],[0.5,3.0,1.2],lens=30,framing='M',subj='sergeant',lead=3,travel=1.0,**C)]),
 dict(id='t_garden',place='garden',join_in='push',join_in_frames=4,stations=[
  St(['1983',1],[-1.2,-1.6,1.7],[1.2,3.8,1.3],lens=40,subj='spy',lead=9,hold=0.3),
  St(['admit',1],[2.5,0.5,1.5],[0.5,3.0,1.2],lens=30,framing='M',subj='old_lou',lead=3,hold=0.2,travel=0.9,**C),
  St(['genuine',1],[-3.0,-3.0,2.5],[0.5,4.5,1.0],lens=24,framing='P',subj='spy',lead=6,hold=0.4,travel=0.8,drift=[0.12,0.08,0.0])])]
A=[]
def act(who,at,**o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s']=0.01
    A.append(dict(who=who,at=at,**o))
def place_acts(place, at, rows):
    for who,pos,dir_,pose in rows:
        act(who,at,pos=pos,place=place,view='34',dir=dir_,pose=pose,face='k:standard')
place_acts('stream',0,[('grandchild',[-0.4,0.35,0],1,'m:idle/C'),('boy',[0.8,1.2,0],-1,'m:idle/A'),
 ('farmer',[2.2,0.2,0],-1,'m:walk/A'),('waitress',[-2.0,2.0,0],1,'m:idle/B'),
 ('carrier_short',[1.2,2.2,0],-1,'m:idle/A'),('carrier_stocky',[-2.6,4.2,0],1,'m:idle/A')])
act('boy',['july',1],pose='m:inspect/A',face='k:surprised')
act('grandchild',['stream',1],pose='m:walk/A',face='k:standard')
act('boy',['camera',1],pose='m:inspect/A',face='k:concentrate')
act('grandchild',['plate',1],face='k:surprised'); act('farmer',['plate',1],face='k:think')
place_acts('house',['father',2,-4],[('farmer',[0.0,1.2,0],1,'m:idle/B'),('grandchild',[0.8,1.8,0],-1,'m:idle/A'),
 ('boy',[-0.8,2.2,0],1,'m:idle/A'),('waitress',[-1.5,4.5,0],1,'m:idle/A'),
 ('carrier_short',[2.0,3.4,0],-1,'m:idle/A'),('carrier_stocky',[-2.6,3.2,0],1,'m:idle/A'),
 ('interpreter',[3.5,5.5,0],-1,'m:idle/B')])
act('farmer',['cardboard',1],pose='m:inspect/A',face='k:shocked')
act('grandchild',['bans',1],face='k:think')
act('interpreter',['doyle',1],pose='m:inspect/A',face='k:surprised')
place_acts('study',['creator',1,-4],[('interpreter',[0.0,1.2,0],1,'m:idle/B'),('sergeant',[0.8,1.8,0],-1,'m:idle/A'),
 ('lou',[-2.4,4.8,0],1,'m:idle/A'),('carrier_tall',[2.4,4.6,0],-1,'m:idle/A'),
 ('carrier_stocky',[-3.2,2.8,0],1,'m:idle/A'),('grandchild',[3.2,5.2,0],-1,'m:idle/A')])
act('interpreter',['publishes',1],pose='m:inspect/A',face='k:surprised')
act('sergeant',['proof',1],face='k:think')
act('lou',['world',1],pose='m:walk/A',face='k:surprised')
act('carrier_tall',['decades',1],face='k:think')
place_acts('garden',['1983',1,-4],[('spy',[0.0,1.2,0],1,'m:idle/B'),('old_lou',[0.8,1.8,0],-1,'m:idle/A'),
 ('lou',[-1.5,4.5,0],1,'m:idle/A'),('carrier_tall',[2.0,3.4,0],-1,'m:idle/A'),
 ('carrier_stocky',[-2.8,3.0,0],1,'m:idle/A'),('waitress',[3.2,5.2,0],-1,'m:idle/B')])
act('old_lou',['admit',1],pose='m:inspect/A',face='k:think')
act('spy',['cardboard',2],face='k:think')
act('spy',['fifth',1],pose='m:inspect/A',face='k:surprised')
act('old_lou',['genuine',1],face='k:think')
SUBJ={'Two girls hand':'grandchild','It is July':'boy','She and her':'grandchild',
 'They say fairies':'boy','The developed plate':'grandchild','Her father calls':'farmer',
 'Two years later':'interpreter','The creator of':'interpreter','Three more photographs':'sergeant',
 'In 1983':'old_lou','But Frances insists':'spy'}
sents=[]; i=0
for raw in open(os.path.join(EP,'script.txt'),encoding='utf-8'):
    line=raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+',line):
        nw=len(frag.split())
        if nw:
            who=next((v for k2,v in SUBJ.items() if frag.startswith(k2)),'grandchild')
            sents.append(dict(text=frag.strip(),words=[i,i+nw-1],subject=who)); i+=nw
assert i==len(W),(i,len(W))
places={'stream':dict(set='ghost',zone='greenland',light='day',backdrop=40,events=dict(letters=fr('plate',1)),post=dict(dust=0.2)),
 'house':dict(set='ghost',zone='cottage',light='day',backdrop=40,events=dict(darkness=fr('cardboard',1)),post=dict(dust=0.2)),
 'study':dict(set='ghost',zone='village',light='day',backdrop=40,events=dict(argues=fr('publishes',1)),post=dict(dust=0.2)),
 'garden':dict(set='ghost',zone='field',light='day',backdrop=40,events=dict(mother=fr('fifth',1)),post=dict(dust=0.2))}
why='Opens on two girls with a fairy photograph; closes on the fifth photograph still defended.'
film=dict(title='COTTINGLEY FAIRIES — THE PHOTOGRAPH THAT FOOLED SHERLOCK HOLMES CREATOR',fps=30,size=[1080,1920],
 end=END,kit3d=True,words='voice/words.json',puppet_pkg=['cast','../../templates/vector2d_characters/code'],
 post=dict(dof=0),camera_idea=dict(name='Cardboard fairies, real belief',why=why,
 signature='On genuine the camera holds wide on the garden.'),
 cast={c:dict(puppet='cast:'+c,height=h,heads_tall=ht) for c,h,ht in
  (('lou',1.78,2.9),('carrier_tall',1.9,3.0),('carrier_stocky',1.72,2.8),('carrier_short',1.65,2.8),
   ('boy',1.55,2.6),('farmer',1.7,2.9),('sergeant',1.75,2.8),('spy',1.7,2.9),('interpreter',1.78,2.9),
   ('waitress',1.7,2.9),('grandchild',1.45,2.5),('old_lou',1.68,2.8))},
 places=places,props=dict(basket=dict(pos=[1.3,4.2,0]),table=dict(pos=[0,2,0]),hay=dict(pos=[0,4,0])),
 takes=takes,acts=A,sentences=sents,kicks=[dict(at=['plate',1],amp=0.3)],
 fx=[dict(at=['plate',1],kind='glint',pos=[-0.4,0.35,1.2]),
     dict(at=['publishes',1],kind='spark',pos=[0.0,1.2,1.8]),
     dict(at=['fifth',1],kind='glint',pos=[0.5,3.0,1.6])],
 moods=[dict(at=['july',1],look='warm_up'),dict(at=['cardboard',1],look='cold_blue'),
  dict(at=['publishes',1],look='warm_up'),dict(at=['admit',1],look='cold_blue'),dict(at=['genuine',1],look='cold_blue')],
 camera_standard='fortress',camera_life=dict(rest_mult=3.0,push=0.0022),
 joins=[dict(take='t_house',kind='dissolve',frames=6,why=why),
        dict(take='t_study',kind='dissolve',frames=6,why=why),
        dict(take='t_garden',kind='dissolve',frames=4,why=why)],
 tween=dict(ones=True,face_frames=0,move_blend=6),
 motion_polish=dict(enabled=True,head_follow=0.14,hand_follow=0.08,breath=0.55,breath_rate=2.15,auto_blink=True))
film['variants']=dict(enrich=dict(post=dict(ao=1.5,ao_r1=.5,ao_r2=3.0,shadow_follow=55,env=.2),set_detail=True))
json.dump(film,open(os.path.join(EP_DIR,'film.json'),'w'),indent=1,ensure_ascii=False)
def sf(st):
    at=st['at']; f=at if isinstance(at,int) else fr(at[0],at[1])+(at[2] if len(at)>2 else 0)
    return f-st.get('lead',0)
print('film.json written: end',END,'frames,',len(takes),'takes,',len(A),'acts,',len(sents),'sentences')
print('take starts:',[(t['id'],sf(t['stations'][0])) for t in takes]); print('spans:',SPANS)

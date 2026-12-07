"""Writes episodes/maxheadroom/film.json. Adapted from roanoke/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as roanoke, new roles): spy = the pirate in the rubber mask,
sergeant = a WGN engineer, waitress = the woman with the flyswatter, boy = a viewer at home,
farmer = the nine o'clock news anchor, interpreter = a Doctor Who viewer,
lou/carriers = viewers at home, engineers, and FCC men.
"""
import json, os, re
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(os.path.join(EP, 'voice', 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
def St(at, pos, aim, lens=None, subj='sergeant', framing='W', **o):
    if framing == 'W' and lens is None: lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)   # close-ups only
takes = [
 dict(id='t_livingroom', place='livingroom', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='boy', hold=0.3),
   St(['flickers', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='lou', lead=3, hold=0.3, travel=0.8, **C),
   St(['stares', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9)], join_out='push'),
 dict(id='t_studio', place='studio', join_in='push', join_in_frames=6, stations=[
   St(['sways', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
   St(['engineers', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
   St(['returns', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='spy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_rooftop', place='rooftop', join_in='push', join_in_frames=6, stations=[
   St(['talks', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
   St(['rambles', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9, **C),
   St(['spanks', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
 dict(id='t_control', place='control', join_in='push', join_in_frames=4, stations=[
   St(['never', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['nameless', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['remembers', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='sergeant', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
WALK = 1.1
def go(who, at, to, frm, speed=WALK, pose='m:walk/A', then=None, **o):
    import math as _m; d = _m.dist(frm[:2], to[:2]); s_ = round(max(.3, d / speed), 2)
    act(who, at, pos=to, move_s=s_, linear=True, pose=pose, **o)
    f0 = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    if then: act(who, f0 + int(s_ * 30) + 1, pose=then)
    return s_
# --- livingroom (night): the nine o'clock news is on — a family watches at home
act('boy', 0, pos=[-0.4, 0.35, 0], place='livingroom', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('lou', 0, pos=[-2.0, 2.0, 0], place='livingroom', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', 0, pos=[3.2, 4.2, 0], place='livingroom', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', 0, pos=[1.2, 2.2, 0], place='livingroom', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[2.2, 0.2, 0], place='livingroom', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['mask', 1], face='k:shocked')                     # a man in a rubber mask hijacks Chicago television
act('lou', ['flickers', 1], face='k:surprised')               # the screen flickers
act('waitress', ['stares', 1], face='k:shocked')              # a fake Max Headroom stares out of it
act('carrier_stocky', ['stares', 1], face='k:surprised')
act('farmer', ['stares', 1], face='k:think')
# --- studio (night): the WGN news desk — the anchor, the engineers, and the cut link
act('farmer', ['sways', 1, -4], pos=[0.0, 1.2, 0], place='studio', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['sways', 1, -4], pos=[0.8, 1.8, 0], place='studio', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['sways', 1, -4], pos=[-1.5, 4.5, 0], place='studio', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['sways', 1, -4], pos=[2.0, 3.4, 0], place='studio', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['sways', 1, -4], pos=[3.5, 5.5, 0], place='studio', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('farmer', ['sways', 1], pose='m:inspect/A')              # he sways, he buzzes, he says nothing that makes sense
act('sergeant', ['engineers', 1], pose='m:inspect/A')         # engineers at WGN cut the link
act('carrier_short', ['engineers', 1], pose='m:walk/A')
act('interpreter', ['returns', 1], face='k:surprised')        # two hours later, he returns — during Doctor Who
act('spy', ['returns', 1], pose='m:whisper/A', face='k:slyWink')
# --- rooftop (night): the pirate's transmitter — the mask, the ramble, the flyswatter
act('spy', ['talks', 1, -4], pos=[1.3, 3.5, 0], place='rooftop', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['talks', 1, -4], pos=[0.0, 1.2, 0], place='rooftop', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['talks', 1, -4], pos=[2.0, 3.4, 0], place='rooftop', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['talks', 1, -4], pos=[-2.5, 1.2, 0], place='rooftop', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['talks', 1], face='k:concentrate')                # now he talks for a full ninety seconds
act('carrier_tall', ['rambles', 1], pose='m:inspect/A')       # he rambles about his brother, about Pepsi
act('lou', ['rambles', 1], face='k:surprised')
act('waitress', ['spanks', 1], pose='m:inspect/A')            # then a woman spanks him with a flyswatter
act('spy', ['spanks', 1], pose='m:whisper/A', face='k:slyWink')
# --- control (night): the hunt — the station and the FCC never find him
act('sergeant', ['never', 1, -4], pos=[2.0, 3.4, 0], place='control', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('interpreter', ['never', 1, -4], pos=[-1.0, 4.0, 0], place='control', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['never', 1, -4], pos=[3.5, 5.5, 0], place='control', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['never', 1, -4], pos=[-2.5, 1.2, 0], place='control', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('sergeant', ['never', 1], pose='m:inspect/A')             # the station never finds him, and the FCC never finds him either
act('carrier_tall', ['never', 1], face='k:surprised')
act('interpreter', ['nameless', 1], face='k:shocked')         # thirty-eight years later, the pirate is still nameless
act('sergeant', ['remembers', 1], face='k:think')             # but Chicago still remembers his face
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'boy' if 'rubber mask' in L or 'twenty-second' in L or 'fake max' in L else 'sergeant' if 'engineers at wgn' in L or 'station never' in L or 'nameless' in L else 'spy' if 'sways' in L or 'returns' in L or 'talks' in L or 'rambles' in L else 'waitress' if 'spanks' in L else 'farmer'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'livingroom': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(mask=fr('mask', 1)), post=dict(dust=0.2)),
 'studio': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(engineers=fr('engineers', 1)), post=dict(dust=0.2)),
 'rooftop': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(spanks=fr('spanks', 1)), post=dict(dust=0.2)),
 'control': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(nameless=fr('nameless', 1)), post=dict(dust=0.2)),
}
film = dict(title='THE MAX HEADROOM BROADCAST HIJACK', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The mask outlives the man', why='The film opens on a family watching the nine o\'clock news — and closes on the same masked face still remembered, the man behind it still nameless.', signature='On "moons" the camera holds on the swaying masked figure as the whole city watches.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['flickers', 1], amp=0.3)],
  fx=[dict(at=['mask', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['spanks', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['remembers', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['mask', 1], look='warm_gold'), dict(at=['engineers', 1], look='warm_up'), dict(at=['spanks', 1], look='warm_up'),
         dict(at=['flickers', 1], look='cold_blue'), dict(at=['nameless', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_studio', kind='dissolve', frames=6, why='living room to news studio: the hijack begins'),
         dict(take='t_rooftop', kind='dissolve', frames=6, why='studio to rooftop: the pirate returns'),
         dict(take='t_control', kind='dissolve', frames=4, why='rooftop to control room: the hunt for the pirate')],
  tween=dict(ones=True, face_frames=0, move_blend=6), motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
json.dump(film, open(os.path.join(EP, 'film.json'), 'w'), indent=1, ensure_ascii=False)
# report take start frames (= place span starts) for make_places.py
def station_frame(st):
    at = st['at']
    f = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    return f - st.get('lead', 0)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', sum(len(t['stations']) for t in takes), 'stations,', len(A), 'acts')
print('take starts:', [(t['id'], station_frame(t['stations'][0])) for t in takes])

"""Writes episodes/green-children/film.json. Adapted from mary-celeste/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as mary-celeste, new roles): sergeant = Richard de Calne (landowner),
waitress = Agnes, the green girl (grown, telling her tale), boy = the green boy,
farmer = the lead harvester, lou/carriers = harvesters and villagers,
spy = William of Newburgh (chronicler monk), interpreter = the priest who baptises them."""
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
 dict(id='t_field', place='field', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='boy', hold=0.3),
   St(['green', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='waitress', lead=3, hold=0.3, travel=0.8, **C),
   St(['harvesters', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9),
   St(['beans', 1], [1.6, -1.2, 1.4], [-0.3, 0.5, 1.2], lens=40, framing='C', subj='boy', lead=3, hold=0.3, **C)], join_out='push'),
 dict(id='t_village', place='village', join_in='push', join_in_frames=6, stations=[
   St(['villagers', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['dies', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9),
   St(['green', 2], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_cottage', place='cottage', join_in='push', join_in_frames=6, stations=[
   St(['girl', 2], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='waitress', lead=9, hold=0.3),
   St(['speak', 2], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, hold=0.2, travel=0.9, **C),
   St(['sun', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
 dict(id='t_green', place='greenland', join_in='push', join_in_frames=4, stations=[
   St(['there', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='waitress', lead=9, hold=0.3),
   St(['bells', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9, **C),
   St(['step', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], lens=35, framing='M', subj='interpreter', lead=3, travel=1.0, **C),
   St(['ours', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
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
# --- field (day): the harvest field by the wolf pit — the children walk out, green
act('boy', 0, pos=[-0.4, 0.35, 0], place='field', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', 0, pos=[1.2, 2.2, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', 0, pos=[2.2, 0.2, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[-2.0, 2.0, 0], place='field', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', 0, pos=[0.9, 3.4, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', 0, pos=[3.2, 4.2, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', ['green', 1], face='k:shocked')                     # their skin is green
act('farmer', ['harvesters', 1], pose='m:inspect/A')                # harvesters find them
act('boy', ['harvesters', 1], face='k:surprised')
act('carrier_stocky', ['harvesters', 1], face='k:surprised')
act('boy', ['beans', 1], pose='m:inspect/A')                        # they eat only raw broad beans
act('waitress', ['beans', 1], face='k:think')
# --- village (day): Woolpit village — taken in, baptised, the boy dies
act('sergeant', ['villagers', 1, -4], pos=[0.0, 1.2, 0], place='village', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['villagers', 1, -4], pos=[0.8, 1.8, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['villagers', 1, -4], pos=[-1.5, 4.5, 0], place='village', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('interpreter', ['villagers', 1, -4], pos=[2.0, 3.4, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['villagers', 1, -4], pos=[-2.5, 1.2, 0], place='village', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['villagers', 1, -4], pos=[3.5, 5.5, 0], place='village', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('sergeant', ['villagers', 1], pose='m:inspect/A')               # the villagers take them in
act('carrier_short', ['villagers', 1], pose='m:walk/A')
act('boy', ['dies', 1], face='k:surprised')                         # the boy sickens and dies
act('waitress', ['dies', 1], face='k:shocked')
act('interpreter', ['green', 2], pose='m:whisper/A', face='k:slyWink')  # still green, still silent
# --- cottage (interior): the girl survives, learns to speak, tells of St Martin's Land
act('waitress', ['girl', 2, -4], pos=[1.3, 3.5, 0], place='cottage', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', ['girl', 2, -4], pos=[0.0, 1.2, 0], place='cottage', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['girl', 2, -4], pos=[2.0, 3.4, 0], place='cottage', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', ['girl', 2], face='k:concentrate')                  # the girl survives, her green fades
act('interpreter', ['speak', 2], pose='m:inspect/A')                # at last she learns to speak
act('waitress', ['speak', 2], face='k:standard')
act('spy', ['sun', 1], pose='m:whisper/A', face='k:slyWink')        # St Martin's Land, where the sun never shines
act('waitress', ['sun', 1], face='k:think')
# --- greenland (day): St Martin's Land — everything green, the cave, the bells, the crossing
act('waitress', ['there', 1, -4], pos=[2.0, 3.4, 0], place='greenland', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('boy', ['there', 1, -4], pos=[-2.5, 1.2, 0], place='greenland', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('interpreter', ['there', 1, -4], pos=[-1.0, 4.0, 0], place='greenland', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('farmer', ['there', 1, -4], pos=[3.5, 5.5, 0], place='greenland', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_tall', ['there', 1, -4], pos=[3.2, 4.2, 0], place='greenland', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', ['there', 1], pose='m:inspect/A')                   # everything is green
act('boy', ['bells', 1], pose='m:inspect/A', face='k:surprised')    # they hear bells
act('carrier_tall', ['bells', 1], face='k:surprised')
act('interpreter', ['bells', 1], face='k:shocked')
act('waitress', ['step', 1], pose='m:walk/A', face='k:think')       # they step toward the sound
act('boy', ['step', 1], pose='m:walk/A')
act('waitress', ['ours', 1], face='k:think')                        # and step out of their world into ours
act('interpreter', ['ours', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'boy' if 'beans' in L else 'farmer' if 'harvesters' in L else 'sergeant' if 'villagers' in L else 'boy' if 'dies' in L else 'interpreter' if 'speak' in L else 'spy' if 'sun' in L else 'boy' if 'bells' in L else 'interpreter' if 'step' in L else 'waitress'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'field': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(green=fr('green', 1)), post=dict(dust=0.2)),
 'village': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(villagers=fr('villagers', 1)), post=dict(dust=0.2)),
 'cottage': dict(set='ghost', zone='cottage', light='interior', backdrop=8, events=dict(girl=fr('girl', 2)), post=dict(dust=0.3)),
 'greenland': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(bells=fr('bells', 1)), post=dict(dust=0.2)),
}
film = dict(title='GREEN CHILDREN OF WOOLPIT', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The crossing is the loop', why='The film opens on a bright harvest field where two green children walk out of a pit — and closes on a bright green land where the same children step out of their world into ours.', signature='On "ours" the camera settles on the empty green field, the children gone from the frame.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['bells', 1], amp=0.3)],
  fx=[dict(at=['green', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['beans', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['ours', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['green', 1], look='warm_gold'), dict(at=['villagers', 1], look='warm_up'), dict(at=['girl', 2], look='warm_up'),
         dict(at=['sun', 1], look='cold_blue'), dict(at=['there', 1], look='warm_up'), dict(at=['ours', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_village', kind='dissolve', frames=6, why='field to village: taken in'),
         dict(take='t_cottage', kind='dissolve', frames=6, why='village to cottage: she learns to speak'),
         dict(take='t_green', kind='dissolve', frames=4, why='cottage to St Martin\'s Land: the crossing')],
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

"""Writes episodes/tunguska/film.json. Adapted from green-children/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as green-children, new roles): sergeant = Leonid Kulik (expedition leader),
farmer = Semyon Semenov (the Vanavara trader, eyewitness), waitress = Anna Semenova (his wife),
boy = a young Evenki hunter, spy = the expedition surveyor, interpreter = the Evenki guide,
lou/carriers = forest workers, villagers and expedition members."""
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
 dict(id='t_taiga', place='taiga', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='boy', hold=0.3),
   St(['sun', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='farmer', lead=3, hold=0.3, travel=0.8, **C),
   St(['splits', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9),
   St(['fire', 1], [1.6, -1.2, 1.4], [-0.3, 0.5, 1.2], lens=40, framing='C', subj='boy', lead=3, hold=0.3, **C)], join_out='push'),
 dict(id='t_village', place='village', join_in='push', join_in_frames=6, stations=[
   St(['chair', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
   St(['trees', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9),
   St(['heard', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_blast', place='blast', join_in='push', join_in_frames=6, stations=[
   St(['nineteen', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['ring', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['telegraph', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, travel=1.0, **C)]),
 dict(id='t_camp', place='camp', join_in='push', join_in_frames=4, stations=[
   St(['digs', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['crater', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['untouched', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='sergeant', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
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
# --- taiga (dawn): the Siberian forest — the fireball, Semenov at the post, the sky splits
act('boy', 0, pos=[-0.4, 0.35, 0], place='taiga', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('farmer', 0, pos=[1.2, 2.2, 0], place='taiga', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[2.2, 0.2, 0], place='taiga', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[-2.0, 2.0, 0], place='taiga', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', 0, pos=[3.2, 4.2, 0], place='taiga', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['sun', 1], face='k:shocked')                     # a fireball brighter than the sun
act('boy', ['splits', 1], pose='m:inspect/A')                   # the sky splits in two
act('carrier_stocky', ['splits', 1], face='k:surprised')
act('waitress', ['fire', 1], face='k:think')                    # fire pours down like rain
# --- village (day): the Vanavara trading post — thrown from his chair, the trees fall, heard far away
act('farmer', ['chair', 1, -4], pos=[0.0, 1.2, 0], place='village', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['chair', 1, -4], pos=[0.8, 1.8, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['chair', 1, -4], pos=[-1.5, 4.5, 0], place='village', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('lou', ['chair', 1, -4], pos=[2.0, 3.4, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['chair', 1, -4], pos=[3.5, 5.5, 0], place='village', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('farmer', ['chair', 1], pose='m:inspect/A')                 # the blast throws him from his chair
act('carrier_short', ['chair', 1], pose='m:walk/A')
act('boy', ['trees', 1], face='k:surprised')                    # eighty million trees fall flat
act('waitress', ['trees', 1], face='k:shocked')
act('lou', ['heard', 1], pose='m:whisper/A', face='k:slyWink')  # heard eight hundred kilometres away
# --- blast (day): the flattened forest, 1927 — Kulik enters, the ring, the telegraph-pole trees
act('sergeant', ['nineteen', 1, -4], pos=[1.3, 3.5, 0], place='blast', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', ['nineteen', 1, -4], pos=[0.0, 1.2, 0], place='blast', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['nineteen', 1, -4], pos=[2.0, 3.4, 0], place='blast', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['nineteen', 1, -4], pos=[-2.5, 1.2, 0], place='blast', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['nineteen', 1, -4], pos=[3.2, 4.2, 0], place='blast', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['nineteen', 1], face='k:concentrate')          # nineteen years pass
act('interpreter', ['ring', 1], pose='m:inspect/A')             # the trees felled in a ring
act('spy', ['ring', 1], face='k:standard')
act('sergeant', ['telegraph', 1], pose='m:whisper/A', face='k:slyWink')  # like telegraph poles
act('interpreter', ['telegraph', 1], face='k:think')
# --- camp (day): Kulik's expedition camp — he digs for a crater and finds nothing
act('sergeant', ['digs', 1, -4], pos=[2.0, 3.4, 0], place='camp', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('spy', ['digs', 1, -4], pos=[-2.5, 1.2, 0], place='camp', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('interpreter', ['digs', 1, -4], pos=[-1.0, 4.0, 0], place='camp', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['digs', 1, -4], pos=[3.5, 5.5, 0], place='camp', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('sergeant', ['digs', 1], pose='m:inspect/A')                # he digs for a crater
act('spy', ['crater', 1], pose='m:inspect/A', face='k:surprised')  # and finds nothing
act('carrier_tall', ['crater', 1], face='k:surprised')
act('interpreter', ['untouched', 1], face='k:shocked')         # the ground stays untouched
act('sergeant', ['untouched', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'farmer' if 'semenov' in L or 'vanavara' in L else 'farmer' if 'splits' in L or 'chair' in L or 'sun' in L else 'boy' if 'eighty' in L or 'trees fall' in L else 'waitress' if 'heard' in L or 'europe' in L else 'sergeant' if 'nineteen' in L or 'kulik' in L or 'ring' in L or 'crater' in L or 'digs' in L or 'untouched' in L or 'ground' in L else 'spy' if 'telegraph' in L else 'waitress'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'taiga': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(sun=fr('sun', 1)), post=dict(dust=0.2)),
 'village': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(chair=fr('chair', 1)), post=dict(dust=0.2)),
 'blast': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(ring=fr('ring', 1)), post=dict(dust=0.2)),
 'camp': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(crater=fr('crater', 1)), post=dict(dust=0.2)),
}
film = dict(title='THE TUNGUSKA EXPLOSION', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The sky does the damage', why='The film opens on a bright Siberian forest where a fireball tears across the sky — and closes on an expedition camp where the diggers find the ground untouched.', signature='On "untouched" the camera settles on the empty camp, the diggers gone from the frame, the forest standing bare behind them.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['blast', 1], amp=0.3)],
  fx=[dict(at=['sun', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['fire', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['untouched', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['sun', 1], look='warm_gold'), dict(at=['chair', 1], look='warm_up'), dict(at=['crater', 1], look='warm_up'),
         dict(at=['ring', 1], look='cold_blue'), dict(at=['forest', 2], look='warm_up'), dict(at=['untouched', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_village', kind='dissolve', frames=6, why='taiga to trading post: the blast throws him'),
         dict(take='t_blast', kind='dissolve', frames=6, why='trading post to flattened forest: nineteen years later'),
         dict(take='t_camp', kind='dissolve', frames=4, why='flattened forest to expedition camp: he digs')],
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

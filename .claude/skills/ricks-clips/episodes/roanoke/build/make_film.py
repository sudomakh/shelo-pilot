"""Writes episodes/roanoke/film.json. Adapted from tunguska/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as tunguska, new roles): sergeant = John White (governor of the colony),
farmer = Ananias Dare (a settler), waitress = Eleanor Dare (his wife, mother of Virginia Dare),
boy = a settler child, spy = the ship's chronicler, interpreter = Manteo (the Croatoan interpreter),
lou/carriers = settlers and crew.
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
 dict(id='t_shore', place='shore', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='boy', hold=0.3),
   St(['leads', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='sergeant', lead=3, hold=0.3, travel=0.8, **C),
   St(['build', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9)], join_out='push'),
 dict(id='t_village', place='village', join_in='push', join_in_frames=6, stations=[
   St(['sails', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['three', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9),
   St(['returns', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_empty', place='empty', join_in='push', join_in_frames=6, stations=[
   St(['village', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['bodies', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['clue', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, travel=1.0, **C)]),
 dict(id='t_search', place='search', join_in='push', join_in_frames=4, stations=[
   St(['names', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['never', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['centuries', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='sergeant', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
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
# --- shore (day): the landing, 1587 — the settlers come ashore on Roanoke Island
act('boy', 0, pos=[-0.4, 0.35, 0], place='shore', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('farmer', 0, pos=[1.2, 2.2, 0], place='shore', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[2.2, 0.2, 0], place='shore', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[-2.0, 2.0, 0], place='shore', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', 0, pos=[3.2, 4.2, 0], place='shore', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['vanish', 1], face='k:shocked')                     # one hundred and fifteen settlers vanish
act('farmer', ['leads', 1], pose='m:inspect/A')                # John White leads their families ashore
act('carrier_stocky', ['leads', 1], face='k:surprised')
act('waitress', ['build', 1], face='k:think')                  # they build houses, plant crops
# --- village (day): the colony at home — houses, crops, and a place called home
act('farmer', ['sails', 1, -4], pos=[0.0, 1.2, 0], place='village', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['sails', 1, -4], pos=[0.8, 1.8, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['sails', 1, -4], pos=[-1.5, 4.5, 0], place='village', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('lou', ['sails', 1, -4], pos=[2.0, 3.4, 0], place='village', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['sails', 1, -4], pos=[3.5, 5.5, 0], place='village', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('sergeant', ['sails', 1], pose='m:inspect/A')              # White sails back to England
act('carrier_short', ['sails', 1], pose='m:walk/A')
act('boy', ['three', 1], face='k:surprised')                   # three years pass
act('waitress', ['three', 1], face='k:shocked')
act('lou', ['returns', 1], pose='m:whisper/A', face='k:slyWink')  # his ship returns, 18 August 1590
# --- empty (day): the village stands empty, 1590 — houses taken down, fences still standing
act('sergeant', ['village', 1, -4], pos=[1.3, 3.5, 0], place='empty', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', ['village', 1, -4], pos=[0.0, 1.2, 0], place='empty', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['village', 1, -4], pos=[2.0, 3.4, 0], place='empty', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['village', 1, -4], pos=[-2.5, 1.2, 0], place='empty', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['village', 1, -4], pos=[3.2, 4.2, 0], place='empty', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['village', 1], face='k:concentrate')          # the village stands empty
act('interpreter', ['bodies', 1], pose='m:inspect/A')          # no bodies, no blood, no sign of a fight
act('spy', ['bodies', 1], face='k:standard')
act('sergeant', ['clue', 1], pose='m:whisper/A', face='k:slyWink')  # one clue survives: CROATOAN
act('interpreter', ['clue', 1], face='k:think')
# --- search (day): the storm search — the friendly island is named, but the storm drives the ship away
act('sergeant', ['names', 1, -4], pos=[2.0, 3.4, 0], place='search', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('spy', ['names', 1, -4], pos=[-2.5, 1.2, 0], place='search', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('interpreter', ['names', 1, -4], pos=[-1.0, 4.0, 0], place='search', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['names', 1, -4], pos=[3.5, 5.5, 0], place='search', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('sergeant', ['names', 1], pose='m:inspect/A')              # it names a friendly island nearby
act('spy', ['never', 1], pose='m:inspect/A', face='k:surprised')  # he never comes back
act('carrier_tall', ['never', 1], face='k:surprised')
act('interpreter', ['centuries', 1], face='k:shocked')         # four centuries later, the word is still there
act('sergeant', ['centuries', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'boy' if 'vanish' in L else 'sergeant' if 'white' in L or 'sails' in L or 'three years' in L or 'village stands' in L or 'bodies' in L or 'never comes' in L or 'storm' in L else 'farmer' if 'houses' in L or 'crops' in L or 'call the place' in L else 'interpreter' if 'croatoan' in L or 'clue' in L else 'waitress'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'shore': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(vanish=fr('vanish', 1)), post=dict(dust=0.2)),
 'village': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(sails=fr('sails', 1)), post=dict(dust=0.2)),
 'empty': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(clue=fr('clue', 1)), post=dict(dust=0.2)),
 'search': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(storm=fr('storm', 1)), post=dict(dust=0.2)),
}
film = dict(title='THE LOST COLONY OF ROANOKE', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The word outlives the people', why='The film opens on a bright Carolina shore where 115 settlers come ashore — and closes on an empty village where one carved word is all that is left of them.', signature='On "gone" the camera settles on the empty shore, the fence post standing alone, the word still carved in the wood.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['storm', 1], amp=0.3)],
  fx=[dict(at=['vanish', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['storm', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['gone', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['vanish', 1], look='warm_gold'), dict(at=['sails', 1], look='warm_up'), dict(at=['clue', 1], look='warm_up'),
         dict(at=['storm', 1], look='cold_blue'), dict(at=['gone', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_village', kind='dissolve', frames=6, why='shore to colony: White sails away'),
         dict(take='t_empty', kind='dissolve', frames=6, why='colony to empty village: three years later'),
         dict(take='t_search', kind='dissolve', frames=4, why='empty village to the storm search: the clue names an island')],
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

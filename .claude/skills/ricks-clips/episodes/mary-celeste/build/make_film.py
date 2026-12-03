"""Writes episodes/mary-celeste/film.json. Adapted from db-cooper/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as db-cooper, new roles): sergeant = Captain Briggs, waitress = Sarah Briggs,
boy = Sophia (2), spy = first mate Richardson, lou/carriers = crewmen,
farmer = Captain Morehouse (Dei Gratia), interpreter = Gibraltar inquiry official."""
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
 dict(id='t_deck', place='deck', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', hold=0.3),
   St(['lifeboat', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='sergeant', lead=3, hold=0.3, travel=0.8, **C),
   St(['vanish', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9),
   St(['barrels', 1], [1.6, -1.2, 1.4], [-0.3, 0.5, 1.2], lens=40, framing='C', subj='spy', lead=3, hold=0.3, **C)], join_out='push'),
 dict(id='t_cabin', place='cabin', join_in='push', join_in_frames=6, stations=[
   St(['log', 2], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['floats', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
   St(['seaworthy', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_sea', place='sea', join_in='push', join_in_frames=6, stations=[
   St(['water', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
   St(['finds', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9, **C),
   St(['boards', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
 dict(id='t_shore', place='shore', join_in='push', join_in_frames=4, stations=[
   St(['search', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='interpreter', lead=9, hold=0.3),
   St(['blood', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9, **C),
   St(['secret', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], lens=35, framing='M', subj='interpreter', lead=3, travel=1.0, **C),
   St(['back', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='interpreter', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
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
# --- deck (day): the empty ship sailing herself — captain, family, crew, barrels
act('sergeant', 0, pos=[-0.4, 0.35, 0], place='deck', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', 0, pos=[1.2, 2.2, 0], place='deck', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', 0, pos=[2.2, 0.2, 0], place='deck', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[-2.0, 2.0, 0], place='deck', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', 0, pos=[0.9, 3.4, 0], place='deck', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['lifeboat', 1], face='k:concentrate')                    # the lifeboat is gone
act('waitress', ['vanish', 1], face='k:shocked')                          # ten people, gone
act('lou', ['belongings', 1], face='k:think')                             # belongings untouched
act('spy', ['barrels', 1], pose='m:inspect/A')                            # seventeen hundred barrels
# --- cabin (interior): the captain's log ends, the ship waits
act('sergeant', ['log', 2, -4], pos=[0.0, 1.2, 0], place='cabin', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['log', 2, -4], pos=[0.8, 1.8, 0], place='cabin', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['log', 2, -4], pos=[-1.5, 4.5, 0], place='cabin', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('sergeant', ['log', 2], pose='m:inspect/A')                           # the log ends nine days earlier
act('sergeant', ['floats', 1], face='k:think')                            # she still floats
act('waitress', ['seaworthy', 1], face='k:concentrate')
# --- sea (day): the Dei Gratia finds her drifting, boards her
act('farmer', ['water', 1, -4], pos=[1.3, 3.5, 0], place='sea', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', ['water', 1, -4], pos=[0.0, 1.2, 0], place='sea', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['water', 1, -4], pos=[2.0, 3.4, 0], place='sea', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['water', 1, -4], pos=[3.2, 4.2, 0], place='sea', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['finds', 1], pose='m:inspect/A')                           # another ship finds her drifting
act('lou', ['finds', 1], face='k:surprised')
act('spy', ['boards', 1], pose='m:walk/A', face='k:shocked')               # they board her — no one
act('farmer', ['boards', 1], face='k:shocked')
# --- shore (day): the search, the inquiry, the twist
act('interpreter', ['search', 1, -4], pos=[2.0, 3.4, 0], place='shore', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('sergeant', ['search', 1, -4], pos=[-2.5, 1.2, 0], place='shore', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('lou', ['search', 1, -4], pos=[-1.0, 4.0, 0], place='shore', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['search', 1, -4], pos=[3.5, 5.5, 0], place='shore', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('boy', ['search', 1, -4], pos=[1.3, 3.5, 0], place='shore', view='34', dir=-1, pose='m:idle/A', face='k:happy')
act('sergeant', ['search', 1], pose='m:inspect/A')                        # the search sweeps every inch
act('lou', ['search', 1], pose='m:walk/A')
act('carrier_short', ['search', 1], pose='m:walk/B')
act('boy', ['blood', 1], pose='m:inspect/A', face='k:surprised')          # no blood, no struggle
act('sergeant', ['blood', 1], face='k:shocked')
act('interpreter', ['secret', 1], pose='m:whisper/A', face='k:slyWink')   # the sea keeps its secret
act('sergeant', ['secret', 1], face='k:think')
act('interpreter', ['back', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'boy' if 'blood' in L else 'waitress' if 'belongings' in L else 'spy' if 'barrels' in L else 'farmer' if any(x in L for x in ('water', 'finds', 'boards')) else 'interpreter' if any(x in L for x in ('search', 'secret', 'back')) else 'sergeant'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'deck': dict(set='ghost', zone='deck', light='day', backdrop=40, events=dict(barrels=fr('barrels', 1)), post=dict(dust=0.2)),
 'cabin': dict(set='ghost', zone='cabin', light='interior', backdrop=8, events=dict(log=fr('log', 2)), post=dict(dust=0.3)),
 'sea': dict(set='ghost', zone='sea', light='day', backdrop=40, events=dict(finds=fr('finds', 1)), post=dict(dust=0.1)),
 'shore': dict(set='ghost', zone='shore', light='day', backdrop=40, events=dict(search=fr('search', 1)), post=dict(dust=0.2)),
}
film = dict(title='MARY CELESTE', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The vanishing is the loop', why='The film opens on a bright empty deck — a ship sailing herself — and closes on a bright shore where the search finds everything except the people.', signature='On "back" the camera settles on the empty sea, the ship gone from the frame.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(barrels=dict(pos=[0, 4, 0]), table=dict(pos=[0, 2, 0]), basket=dict(pos=[1.3, 4.2, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['boards', 1], amp=0.3)],
  fx=[dict(at=['lifeboat', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['finds', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['secret', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['lifeboat', 1], look='warm_gold'), dict(at=['log', 2], look='warm_up'), dict(at=['water', 1], look='cold_blue'),
         dict(at=['finds', 1], look='spot_dark'), dict(at=['search', 1], look='warm_up'), dict(at=['secret', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_cabin', kind='dissolve', frames=6, why='deck to cabin: the log'),
         dict(take='t_sea', kind='dissolve', frames=6, why='cabin to the open sea: the boarding'),
         dict(take='t_shore', kind='dissolve', frames=4, why='the sea to the shore: the search')],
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

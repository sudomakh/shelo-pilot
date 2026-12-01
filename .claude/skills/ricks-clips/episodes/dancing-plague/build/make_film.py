"""Writes episodes/dancing-plague/film.json. Adapted from dyatlov-pass/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js)."""
import json, os, re
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(os.path.join(EP, 'voice', 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
def St(at, pos, aim, lens=None, subj='waitress', framing='W', **o):
    if framing == 'W' and lens is None: lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)   # close-ups only
takes = [
 dict(id='t_street', place='street', stations=[
   St(0, [5.0, -3.6, 0.9], [0.0, 4.0, 1.3], lens=40, shows=['well'], hold=0.0),
   St(['dancing', 1], [5.2, -2.6, 1.6], [1.6, 1.6, 1.5], lens=30, framing='M', lead=3, hold=0.3, travel=1.6),
   St(['celebrating', 1], [8.0, -7.0, 1.3], [4.0, -3.0, 1.3], lens=40, lead=3, hold=0.3, travel=1.0),
   St(['stop', 2], [4.0, 4.0, 1.45], [2.5, 6.5, 1.4], lens=35, framing='C', subj='lou', lead=3, hold=0.4, travel=1.0, **C),
   St(['thirty', 1], [2.5, 1.0, 2.0], [0.0, 4.0, 1.2], lens=50, framing='O', lead=3, travel=1.5, **C),
   St(['fall', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', lead=3, travel=1.0, **C)], join_out='push'),
 dict(id='t_hall', place='hall', join_in='push', join_in_frames=6, stations=[
   St(['council', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='interpreter', lead=9, hold=0.3),
   St(['cure', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9)]),
 dict(id='t_square', place='square', join_in='push', join_in_frames=6, stations=[
   St(['market', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='waitress', lead=4, hold=0.3),
   St(['stage', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0]),
   St(['backfires', 1], [-1.0, -1.0, 1.8], [-1.0, 2.5, 1.0], lens=35, framing='M', subj='carrier_short', lead=3, travel=1.0, **C),
   St(['hearts', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], lens=24, framing='M', subj='sergeant', lead=9, hold=0.3)]),
 dict(id='t_shrine', place='shrine', join_in='push', join_in_frames=4, stations=[
   St(['march', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='waitress', lead=9, hold=0.3),
   St(['shoes', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9, **C),
   St(['curse', 1], [3.0, 0.5, 1.3], [1.5, 2.5, 1.2], lens=30, framing='M', subj='interpreter', lead=3, travel=1.0)])]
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
# --- street (day): the first dancer, the husband's plea, the crowd joins
act('waitress', 0, pos=[0.99, 1.45, 0], place='street', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('lou', 0, pos=[-1.4, 2.2, 0], place='street', view='34', dir=1, pose='m:idle/A', face='k:concentrate')
act('carrier_tall', 0, pos=[-1.06, 6.36, 0], place='street', view='34', dir=1, pose='m:idle/A', face='k:concentrate')
act('carrier_stocky', 0, pos=[1.4, 5.8, 0], place='street', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', 0, pos=[2.5, 6.5, 0], place='street', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('farmer', 0, pos=[-3.0, 4.0, 0], place='street', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('boy', 0, pos=[3.5, 7.5, 0], place='street', view='34', dir=-1, pose='m:idle/A', face='k:happy')
act('waitress', ['dancing', 1], pose='m:walk/C', face='k:happy')                                    # the trance looks like joy — she cannot stop
act('lou', ['stop', 2], face='k:shocked')                                                            # the husband begs
act('waitress', ['stop', 2], face='k:concentrate')
act('carrier_tall', ['thirty', 1], pose='m:walk/C', face='k:happy')
act('carrier_stocky', ['thirty', 1], pose='m:walk/B', face='k:happy')
act('carrier_short', ['thirty', 1], pose='m:walk/C', face='k:happy')
act('farmer', ['thirty', 1], pose='m:walk/B')
act('boy', ['thirty', 1], pose='m:walk/A', face='k:surprised')
act('waitress', ['fall', 1], pose='m:idle/C', face='k:sleepy')                                      # collapse where she stands
act('carrier_short', ['fall', 1], face='k:shocked')
act('lou', ['fall', 1], face='k:shocked')
# --- hall (interior): the council meets, the doctors prescribe dancing
act('interpreter', ['council', 1, -4], pos=[1.5, 2.5, 0], place='hall', view='34', dir=-1, pose='m:idle/B', face='k:skeptical')
act('spy', ['council', 1, -4], pos=[-0.4, 0.35, 0], place='hall', view='34', dir=1, pose='m:inspect/A', face='k:concentrate')
act('sergeant', ['council', 1, -4], pos=[-2.0, 2.0, 0], place='hall', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['cure', 1], face='k:smug', pose='m:board/A')                                            # the physician presents the cure
act('interpreter', ['cure', 1], face='k:think')
# --- square (day): the stage, the musicians, the backfire
act('waitress', ['market', 1, -4], pos=[2.0, 3.4, 0], place='square', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('carrier_short', ['market', 1, -4], pos=[-1.0, 4.0, 0], place='square', view='34', dir=1, pose='m:idle/C', face='k:sleepy')
act('waitress', ['stage', 1], pose='m:walk/C', face='k:happy')
act('carrier_tall', ['stage', 1], pose='m:walk/C', face='k:happy')
act('carrier_stocky', ['stage', 1], pose='m:walk/B')
act('carrier_short', ['backfires', 1], pose='m:walk/C', face='k:shocked')
act('sergeant', ['hearts', 1], pose='m:inspect/A', face='k:shocked')
act('farmer', ['hearts', 1], face='k:shocked')
# --- shrine (day): the march, the red shoes, the twist
act('waitress', ['march', 1, -4], pos=[1.3, 3.5, 0], place='shrine', view='34', dir=1, pose='m:walk/B', face='k:concentrate')
act('lou', ['march', 1, -4], pos=[-2.6, 1.15, 0], place='shrine', view='34', dir=1, pose='m:walk/A', face='k:standard')
act('waitress', ['shoes', 1], pose='m:idle/A', face='k:concentrate')
act('interpreter', ['curse', 1], face='k:slyWink', pose='m:whisper/A')
act('waitress', ['curse', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'interpreter' if any(x in L for x in ('council', 'nobody', 'curse')) else 'spy' if 'cure' in L else 'sergeant' if any(x in L for x in ('hearts', 'bans')) else 'carrier_short' if any(x in L for x in ('backfires', 'hundred')) else 'lou' if any(x in L for x in ('begs', 'husband', 'collapses')) else 'waitress'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {}
for name, light, extra in (('street', 'day', {}), ('hall', 'interior', {}), ('square', 'day', {}), ('shrine', 'day', {})):
    places[name] = dict(set='ghost', zone=name, light=light, backdrop=8 if name == 'hall' else 40,
                        events={'street': dict(dance=fr('dancing'), fall=fr('fall')), 'square': dict(stage=fr('stage'))}.get(name, {}), **extra)
DUST = dict(street=.3, hall=.3, square=.2, shrine=.1)
for name in places: places[name]['post'] = dict(dust=DUST[name])
film = dict(title='THE DANCING PLAGUE', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The dance is the loop', why='The film opens on one woman dancing alone in a street and closes on the same street, empty: one pair of red shoes left behind.', signature='On "curse" the camera settles on the empty street, red shoes in the dust.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(well=dict(pos=[0, 4, 0]), stage=dict(pos=[0, 4, 0]), shoes=dict(pos=[0, 0, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['fall', 1], amp=0.3)],
  fx=[dict(at=['dancing', 1], kind='dust', pos=[3.0, 1.3, 0.3]), dict(at=['stage', 1], kind='glint', pos=[2.0, 3.4, 1.6]),
      dict(at=['backfires', 1], kind='spark', pos=[-0.5, 1.4, 0.9]), dict(at=['curse', 1], kind='glint', pos=[1.5, 2.5, 1.8])],
  moods=[dict(at=['dancing', 1], look='warm_gold'), dict(at=['stage', 1], look='warm_gold'), dict(at=['hearts', 1], look='spot_dark'),
         dict(at=['march', 1], look='warm_up'), dict(at=['curse', 1], look='warm_gold')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_hall', kind='dissolve', frames=6, why='street to council chamber: the authorities decide'),
         dict(take='t_square', kind='dissolve', frames=6, why='chamber to market square: the cure in action'),
         dict(take='t_shrine', kind='dissolve', frames=4, why='from the square to the shrine road: the march')],
  tween=dict(ones=True, face_frames=0, move_blend=6), motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
json.dump(film, open(os.path.join(EP, 'film.json'), 'w'), indent=1, ensure_ascii=False)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', sum(len(t['stations']) for t in takes), 'stations,', len(A), 'acts')

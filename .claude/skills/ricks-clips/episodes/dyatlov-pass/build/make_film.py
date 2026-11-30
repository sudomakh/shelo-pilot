"""Writes episodes/dyatlov-pass/film.json. Adapted from ghost-army/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js)."""
import json, os, re
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(os.path.join(EP, 'voice', 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
def St(at, pos, aim, lens=None, subj='lou', framing='W', **o):
    if framing == 'W' and lens is None: lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)   # close-ups only
takes = [
 dict(id='t_slope', place='slope', stations=[
   St(0, [5.0, -3.6, 0.9], [0.0, 4.0, 1.3], lens=40, shows=['tent'], hold=0.0),
   St(['barefoot', 1], [5.2, -2.6, 1.6], [1.6, 1.6, 1.5], lens=30, framing='M', lead=3, hold=0.3, travel=1.6),
   St(['Mountain', 1], [8.0, -7.0, 1.3], [4.0, -3.0, 1.3], lens=40, subj='lou', lead=3, hold=0.3, travel=1.0),
   St(['diaries', 1], [4.0, 4.0, 1.45], [2.5, 6.5, 1.4], lens=35, framing='C', subj='boy', lead=3, hold=0.4, travel=1.0, **C),
   St(['canvas', 1], [2.5, 1.0, 2.0], [0.0, 4.0, 1.2], lens=50, framing='O', lead=3, travel=1.5, **C)], join_out='push'),
 dict(id='t_forest', place='forest', join_in='push', join_in_frames=6, stations=[
   St(['forest', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='lou', lead=4, hold=0.3),
   St(['fire', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], subj='lou', framing='P', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0]),
   St(['tent', 2], [-1.0, -1.0, 1.8], [-1.0, 2.5, 1.0], lens=35, framing='M', subj='carrier_short', lead=3, travel=1.0, **C)]),
 dict(id='t_search', place='search', join_in='push', join_in_frames=6, stations=[
   St(['searchers', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['inside', 2], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
   St(['bodies', 1], [-1.0, -0.2, 1.4], [-2.6, 1.6, 1.1], subj='farmer', framing='M', lead=3, hold=0.2, travel=0.9)]),
 dict(id='t_inquiry', place='inquiry', join_in='push', join_in_frames=4, stations=[
   St(['skull', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], subj='spy', framing='M', lead=9, hold=0.3),
   St(['radiation', 1], [-2.0, -1.2, 1.7], [-0.3, 0.85, 1.15], subj='spy', framing='O', lead=3, travel=1.4, **C),
   St(['force', 1], [3.5, -0.5, 1.5], [1.5, 2.5, 1.3], lens=40, subj='interpreter', lead=4, hold=0.3),
   St(['avalanche', 1], [3.5, -0.5, 1.5], [1.5, 2.5, 1.3], lens=40, subj='interpreter', framing='W', lead=4, hold=0.3),
   St(['survived', 1], [3.0, 0.5, 1.3], [1.5, 2.5, 1.2], lens=30, subj='interpreter', framing='M', lead=3, travel=1.0)])]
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
# --- slope (night camp): the hook, the ordinary evening, the flight
act('lou', 0, pos=[0.99, 1.45, 0], place='slope', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('carrier_tall', 0, pos=[-1.4, 2.2, 0], place='slope', view='34', dir=1, pose='m:idle/A', face='k:concentrate')
act('carrier_stocky', 0, pos=[-1.06, 6.36, 0], place='slope', view='34', dir=1, pose='m:idle/A', face='k:concentrate')
act('carrier_short', 0, pos=[1.4, 5.8, 0], place='slope', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('boy', 0, pos=[2.5, 6.5, 0], place='slope', view='34', dir=-1, pose='m:write/A', face='k:happy')   # writing the diary from the first frame
act('lou', ['cut', 1], pose='m:push/B', face='k:concentrate')                                        # the knife through the canvas
go('lou', ['run', 1], [4.0, -3.0, 0], [0.99, 1.45, 0], speed=4.2, pose='m:run/C', view='side', dir=-1, then='m:idle/A')   # barefoot into the blizzard
go('carrier_tall', ['run', 1], [-3.0, -2.0, 0], [-1.4, 2.2, 0], speed=4.2, pose='m:run/C', view='side', dir=1, then='m:idle/A')
act('carrier_short', ['barefoot', 1], face='k:shocked'); act('carrier_stocky', ['barefoot', 1], face='k:surprised'); act('boy', ['barefoot', 1], face='k:shocked')
act('boy', ['diaries', 1], face='k:proud')
act('lou', ['canvas', 1], pose='m:push/B', face='k:concentrate')
act('lou', ['time', 1], face='k:shocked')
# --- forest (night): the fire under the cedar, the crawl back
act('lou', ['forest', 1, -4], pos=[2.0, 3.4, 0], place='forest', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('carrier_short', ['forest', 1, -4], pos=[-1.0, 4.0, 0], place='forest', view='34', dir=1, pose='m:idle/C', face='k:sleepy')
act('lou', ['fire', 1], pose='m:push/A', face='k:concentrate')
act('carrier_short', ['fire', 1], face='k:proud')
go('carrier_short', ['crawl', 1], [-1.0, 1.0, 0], [-1.0, 4.0, 0], pose='m:walk/C', then='m:idle/C')   # the slow crawl back toward the tent
act('carrier_short', ['freeze', 1], face='k:frozenTongue')
act('lou', ['freeze', 1], face='k:frozenTongue')
# --- search (day): weeks later, the tent and the bodies
act('sergeant', ['searchers', 1, -4], pos=[1.3, 3.5, 0], place='search', view='34', dir=1, pose='m:walk/B', face='k:concentrate')
act('farmer', ['searchers', 1, -4], pos=[-2.6, 1.15, 0], place='search', view='34', dir=1, pose='m:walk/A', face='k:standard')
go('sergeant', ['tent', 3], [0.5, 3.0, 0], [1.3, 3.5, 0], pose='m:walk/B', then='m:inspect/A')
act('sergeant', ['inside', 2], face='k:surprised')
act('farmer', ['bodies', 1], pose='m:inspect/A', face='k:shocked')
act('farmer', ['bones', 1], face='k:shocked'); act('sergeant', ['bones', 1], face='k:think')
# --- inquiry (interior): the evidence, the theory, the twist
act('spy', ['skull', 1, -4], pos=[-0.4, 0.35, 0], place='inquiry', view='34', dir=1, pose='m:inspect/A', face='k:concentrate')
act('interpreter', ['skull', 1, -4], pos=[1.5, 2.5, 0], place='inquiry', view='34', dir=-1, pose='m:idle/B', face='k:skeptical')
act('spy', ['tongue', 1], face='k:shocked')
act('spy', ['radiation', 1], face='k:think', pose='m:write/A')
act('interpreter', ['avalanche', 1], face='k:smug', pose='m:board/A')
act('interpreter', ['survived', 1], face='k:slyWink', pose='m:whisper/A')
act('spy', ['survived', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'sergeant' if any(x in L for x in ('searchers', 'bodies', 'bones')) else 'spy' if any(x in L for x in ('skull', 'tongue', 'radiation')) else 'interpreter' if any(x in L for x in ('inquiry', 'avalanche', 'spoke', 'survived')) else 'carrier_short' if any(x in L for x in ('crawl', 'freeze')) else 'boy' if 'diaries' in L else 'lou'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {}
for name, light, extra in (('slope', 'night', {}), ('forest', 'night', {}), ('search', 'day', {}), ('inquiry', 'interior', {})):
    places[name] = dict(set='ghost', zone=name, light=light, backdrop=8 if name == 'inquiry' else 40,
                        events={'slope': dict(cut=fr('cut'), run=fr('run')), 'forest': dict(fire=fr('fire'))}.get(name, {}), **extra)
DUST = dict(slope=.3, forest=.2, search=.1, inquiry=.3)
for name in places: places[name]['post'] = dict(dust=DUST[name])
for name in ('slope', 'forest'): places[name].setdefault('light_over', {}).update(si=2.0, ai=2.3, amb='#5a6ca8', hor='#33447a')
film = dict(title='THE DYATLOV PASS', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The tent is the loop', why='The film opens on the tent at night and closes on the same tent in daylight, empty: the cut is the mystery.', signature='On "survived" the camera settles on the empty tent, lantern still burning.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9))},
  places=places, props=dict(tent=dict(pos=[0, 4, 0]), lantern=dict(pos=[0, 0, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['cut', 1], amp=0.3)],
  fx=[dict(at=['run', 1], kind='dust', pos=[3.0, 1.3, 0.3]), dict(at=['fire', 1], kind='glint', pos=[2.0, 3.4, 1.6]),
      dict(at=['radiation', 1], kind='spark', pos=[-0.5, 1.4, 0.9]), dict(at=['survived', 1], kind='glint', pos=[1.5, 2.5, 1.8])],
  moods=[dict(at=['tent', 1], look='cold_blue'), dict(at=['fire', 1], look='warm_gold'), dict(at=['searchers', 1], look='warm_up'),
         dict(at=['skull', 1], look='spot_dark'), dict(at=['avalanche', 1], look='cold_blue'), dict(at=['survived', 1], look='warm_gold')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_forest', kind='dissolve', frames=6, why='night to night: a time jump to the cedar'),
         dict(take='t_search', kind='dissolve', frames=6, why='weeks later: night blizzard to daylight search'),
         dict(take='t_inquiry', kind='dissolve', frames=4, why='from the slope to the evidence room')],
  tween=dict(ones=True, face_frames=0, move_blend=6), motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
json.dump(film, open(os.path.join(EP, 'film.json'), 'w'), indent=1, ensure_ascii=False)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', sum(len(t['stations']) for t in takes), 'stations,', len(A), 'acts')

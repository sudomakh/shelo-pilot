"""Writes episodes/db-cooper/film.json. Adapted from dancing-plague/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js)."""
import json, os, re
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(os.path.join(EP, 'voice', 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
def St(at, pos, aim, lens=None, subj='spy', framing='W', **o):
    if framing == 'W' and lens is None: lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)   # close-ups only
takes = [
 dict(id='t_cabin', place='cabin', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', hold=0.3),
   St(['bourbon', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='spy', lead=3, hold=0.3, travel=0.8, **C),
   St(['stewardess', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9),
   St(['parachutes', 1], [1.6, -1.2, 1.4], [-0.3, 0.5, 1.2], lens=40, framing='C', subj='spy', lead=3, hold=0.3, **C)], join_out='push'),
 dict(id='t_tarmac', place='tarmac', join_in='push', join_in_frames=6, stations=[
   St(['lands', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='waitress', lead=9, hold=0.3),
   St(['money', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
   St(['passengers', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='lou', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0]),
   St(['crew', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], lens=24, framing='M', subj='spy', lead=9, hold=0.3)]),
 dict(id='t_sky', place='sky', join_in='push', join_in_frames=6, stations=[
   St(['stairs', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
   St(['jumps', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['strapped', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
 dict(id='t_riverbank', place='riverbank', join_in='push', join_in_frames=4, stations=[
   St(['searches', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['tie', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9, **C),
   St(['real', 1], [1.8, -1.6, 1.7], [-0.2, 1.2, 1.1], lens=35, framing='M', subj='interpreter', lead=3, travel=1.0, **C),
   St(['vanished', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='interpreter', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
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
# --- cabin (interior): the man in the suit, the note, the briefcase
act('spy', 0, pos=[-0.4, 0.35, 0], place='cabin', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', 0, pos=[1.2, 2.2, 0], place='cabin', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[2.2, 0.2, 0], place='cabin', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', 0, pos=[-2.0, 2.0, 0], place='cabin', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['bourbon', 1], face='k:smug')                                   # orders a bourbon, calm as anything
act('spy', ['wires', 1], pose='m:inspect/A')                                # opens the briefcase: wires
act('waitress', ['wires', 1], face='k:shocked')
act('waitress', ['parachutes', 1], face='k:concentrate')
# --- tarmac (day): the exchange — money in, passengers out
act('spy', ['lands', 1, -4], pos=[0.0, 1.2, 0], place='tarmac', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['lands', 1, -4], pos=[0.8, 1.8, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['lands', 1, -4], pos=[-1.5, 4.5, 0], place='tarmac', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('interpreter', ['lands', 1, -4], pos=[-2.6, 3.8, 0], place='tarmac', view='34', dir=1, pose='m:idle/B', face='k:skeptical')
act('lou', ['lands', 1, -4], pos=[2.0, 3.4, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['lands', 1, -4], pos=[3.2, 4.2, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['lands', 1, -4], pos=[1.0, 4.6, 0], place='tarmac', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['lands', 1, -4], pos=[-0.2, 3.8, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:concentrate')
act('farmer', ['lands', 1, -4], pos=[4.2, 3.0, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['lands', 1, -4], pos=[2.8, 5.2, 0], place='tarmac', view='34', dir=-1, pose='m:idle/A', face='k:happy')
act('sergeant', ['money', 1], pose='m:inspect/A')                           # the ransom changes hands
act('interpreter', ['money', 1], face='k:concentrate')
act('lou', ['passengers', 1], pose='m:walk/A')                              # the passengers walk off free
act('carrier_tall', ['passengers', 1], pose='m:walk/C')
act('carrier_stocky', ['passengers', 1], pose='m:walk/B')
act('carrier_short', ['passengers', 1], pose='m:walk/C')
act('farmer', ['passengers', 1], pose='m:walk/B')
act('boy', ['passengers', 1], pose='m:walk/A', face='k:happy')
act('spy', ['crew', 1], pose='m:board/A', face='k:smug')                    # back into the sky
act('waitress', ['crew', 1], face='k:concentrate')
# --- sky (night, rain): the rear stairs, the jump
act('spy', ['stairs', 1, -4], pos=[1.3, 3.5, 0], place='sky', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', ['jumps', 1], pose='m:walk/C', face='k:shocked')                 # he jumps
act('spy', ['strapped', 1], pos=[2.6, 6.2, 0], pose='m:idle/C', face='k:sleepy')  # down in the dark forest — gone
# --- riverbank (day): the search, the tie, the bundles, the twist
act('sergeant', ['searches', 1, -4], pos=[2.0, 3.4, 0], place='riverbank', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['searches', 1, -4], pos=[-2.5, 1.2, 0], place='riverbank', view='34', dir=1, pose='m:idle/B', face='k:skeptical')
act('lou', ['searches', 1, -4], pos=[-1.0, 4.0, 0], place='riverbank', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['searches', 1, -4], pos=[3.5, 5.5, 0], place='riverbank', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('boy', ['searches', 1, -4], pos=[1.3, 3.5, 0], place='riverbank', view='34', dir=-1, pose='m:idle/A', face='k:happy')
act('sergeant', ['searches', 1], pose='m:inspect/A')                        # the search line sweeps the bank
act('lou', ['searches', 1], pose='m:walk/A')
act('carrier_short', ['searches', 1], pose='m:walk/B')
act('boy', ['tie', 1], pose='m:inspect/A', face='k:surprised')              # the kid finds the bundles
act('sergeant', ['tie', 1], face='k:shocked')
act('interpreter', ['real', 1], pose='m:whisper/A', face='k:slyWink')       # the money is real, the man is not
act('sergeant', ['real', 1], face='k:think')
act('interpreter', ['vanished', 1], face='k:think')
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'boy' if any(x in L for x in ('tie', 'bundles', 'riverbank')) else 'sergeant' if any(x in L for x in ('lands', 'searches')) else 'waitress' if 'stewardess' in L else 'lou' if 'passengers' in L else 'interpreter' if any(x in L for x in ('real', 'closes', 'vanished')) else 'spy'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'cabin': dict(set='ghost', zone='cabin', light='interior', backdrop=8, post=dict(dust=0.3)),
 'tarmac': dict(set='ghost', zone='tarmac', light='day', backdrop=40, events=dict(money=fr('money', 1)), post=dict(dust=0.2)),
 'sky': dict(set='ghost', zone='sky', light='night', backdrop=40, events=dict(jump=fr('jumps')), post=dict(dust=0.1),
             light_over=dict(si=2.0, ai=2.3, amb='#5a6ca8', hor='#33447a')),
 'riverbank': dict(set='ghost', zone='riverbank', light='day', backdrop=40, events=dict(bundles=fr('bundles')), post=dict(dust=0.2)),
}
film = dict(title='D.B. COOPER', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The vanishing is the loop', why='The film opens in a bright cabin on a calm man with a briefcase and closes on a bright riverbank where everything he left behind is laid out — except him.', signature='On "vanished" the camera settles on the empty riverbank, three bundles in the sand.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(crates=dict(pos=[0, 4, 0]), dozer=dict(pos=[5, 3, 0]), basket=dict(pos=[1.3, 4.2, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['jumps', 1], amp=0.3)],
  fx=[dict(at=['dollars', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['jumps', 1], kind='spark', pos=[1.3, 3.5, 1.8]),
      dict(at=['bundles', 1], kind='glint', pos=[1.3, 3.5, 0.6]), dict(at=['vanished', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['bourbon', 1], look='warm_gold'), dict(at=['lands', 1], look='warm_up'), dict(at=['stairs', 1], look='cold_blue'),
         dict(at=['jumps', 1], look='spot_dark'), dict(at=['searches', 1], look='warm_up'), dict(at=['vanished', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_tarmac', kind='dissolve', frames=6, why='cabin to tarmac: the exchange'),
         dict(take='t_sky', kind='dissolve', frames=6, why='tarmac to the night sky: the jump'),
         dict(take='t_riverbank', kind='dissolve', frames=4, why='the sky to the riverbank: the search')],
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

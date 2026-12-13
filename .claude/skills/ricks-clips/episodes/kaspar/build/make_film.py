"""Writes episodes/kaspar/film.json. 4 places: square/cellar/study/garden.
Cast: boy=Kaspar, farmer=townsman, carrier_short=townsman, waitress=townswoman,
sergeant=captain, interpreter=teacher, spy=hooded man/stranger, lou/carrier_tall=officials."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
EP_DIR = os.path.dirname(HERE)
STAGE = os.path.dirname(os.path.dirname(EP_DIR))
EP = os.path.dirname(STAGE)
W = json.load(open(os.path.join(EP, 'words.json')))
SEGS = json.load(open(os.path.join(EP, 'line_segs.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
L = {s['line']: round(s['start'] * 30) for s in SEGS}
SPANS = {'square': [0, L[4] - 1], 'cellar': [L[4], L[8] - 1],
         'study': [L[8], L[10] - 1], 'garden': [L[10], END - 1]}
print('spans:', SPANS, 'END', END)
def St(at, pos, aim, lens=None, subj='boy', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_square', place='square', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='boy', hold=0.3),
        St(['letters', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='farmer', lead=3, hold=0.3, travel=0.8, **C),
        St(['father', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_cellar', place='cellar', join_in='push', join_in_frames=6, stations=[
        St(['hidden', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='boy', lead=9, hold=0.3),
        St(['darkness', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9),
        St(['water', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='boy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_study', place='study', join_in='push', join_in_frames=6, stations=[
        St(['argues', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='interpreter', lead=9, hold=0.3),
        St(['fraud', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['dark', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, travel=1.0, **C)]),
    dict(id='t_garden', place='garden', join_in='push', join_in_frames=4, stations=[
        St(['mother', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
        St(['dies', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, hold=0.2, travel=0.9, **C),
        St(['unable', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='interpreter', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
act('boy', 0, pos=[-0.4, 0.35, 0], place='square', view='34', dir=1, pose='m:walk/A', face='k:surprised')
act('farmer', 0, pos=[2.2, 0.2, 0], place='square', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[-2.0, 2.0, 0], place='square', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('carrier_short', 0, pos=[1.2, 2.2, 0], place='square', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['letters', 1], pose='m:idle/A', face='k:concentrate')
act('farmer', ['speak', 1], pose='m:inspect/A', face='k:think')
act('boy', ['repeating', 1], face='k:surprised')
act('boy', ['hidden', 1, -4], pos=[0.0, 1.2, 0], place='cellar', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['hidden', 1, -4], pos=[0.8, 1.8, 0], place='cellar', view='34', dir=-1, pose='m:idle/A', face='k:think')
act('farmer', ['hidden', 1, -4], pos=[-1.5, 4.5, 0], place='cellar', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['hidden', 1, -4], pos=[2.0, 3.4, 0], place='cellar', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['hidden', 1, -4], pos=[3.5, 5.5, 0], place='cellar', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('boy', ['darkness', 1], face='k:shocked')
act('boy', ['bread', 1], pose='m:inspect/A')
act('interpreter', ['argues', 1, -4], pos=[0.0, 1.2, 0], place='study', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('boy', ['argues', 1, -4], pos=[0.8, 1.8, 0], place='study', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['argues', 1, -4], pos=[-1.5, 4.5, 0], place='study', view='34', dir=1, pose='m:idle/A', face='k:think')
act('carrier_tall', ['argues', 1, -4], pos=[2.0, 3.4, 0], place='study', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['argues', 1, -4], pos=[3.5, 5.5, 0], place='study', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('interpreter', ['prince', 1], pose='m:inspect/A', face='k:think')
act('spy', ['dark', 1], pose='m:walk/A', face='k:slyWink')
act('boy', ['dark', 1], face='k:shocked')
act('spy', ['mother', 1, -4], pos=[0.0, 1.2, 0], place='garden', view='34', dir=1, pose='m:idle/B', face='k:slyWink')
act('boy', ['mother', 1, -4], pos=[0.8, 1.8, 0], place='garden', view='34', dir=-1, pose='m:idle/A', face='k:surprised')
act('interpreter', ['mother', 1, -4], pos=[-1.5, 4.5, 0], place='garden', view='34', dir=1, pose='m:idle/A', face='k:think')
act('carrier_tall', ['mother', 1, -4], pos=[2.0, 3.4, 0], place='garden', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['mother', 1, -4], pos=[3.5, 5.5, 0], place='garden', view='34', dir=-1, pose='m:idle/C', face='k:standard')
act('spy', ['stabs', 1], pose='m:walk/A')
act('boy', ['dies', 1], face='k:shocked')
act('interpreter', ['unable', 1], face='k:think')
SUBJ = {'A teenage boy': 'boy', 'It is the': 'boy', 'He can barely': 'boy',
        'He keeps repeating': 'boy', 'One letter says': 'sergeant',
        'The other gives': 'sergeant', 'Kaspar says he': 'boy',
        'He says unseen': 'boy', 'Nuremberg takes': 'interpreter',
        'Europe argues': 'interpreter', 'Then he says': 'spy',
        'In eighteen thirty-three': 'spy', 'Kaspar dies': 'boy'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'boy')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
assert i == len(W), (i, len(W))
places = {
    'square': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(letters=fr('letters', 1)), post=dict(dust=0.2)),
    'cellar': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(darkness=fr('darkness', 1)), post=dict(dust=0.2)),
    'study': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(argues=fr('argues', 1)), post=dict(dust=0.2)),
    'garden': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(mother=fr('mother', 1)), post=dict(dust=0.2)),
}
film = dict(title='KASPAR HAUSER — THE BOY FROM NOWHERE', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'], post=dict(dof=0),
            camera_idea=dict(name='The boy from nowhere',
                why='Opens on a teenager stumbling into Nuremberg with two unsigned letters; closes with him dead, still unable to say who he is.',
                signature='On "still unable to say who he is" the camera holds wide on the empty garden.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.55, 2.6), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['letters', 1], amp=0.3)],
            fx=[dict(at=['letters', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['darkness', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['unable', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['letters', 1], look='warm_up'), dict(at=['darkness', 1], look='cold_blue'),
                   dict(at=['argues', 1], look='warm_up'), dict(at=['mother', 1], look='cold_blue'),
                   dict(at=['unable', 1], look='cold_blue')],
            camera_standard='fortress', camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_cellar', kind='dissolve', frames=6, why='square to cellar: the letters'),
                   dict(take='t_study', kind='dissolve', frames=6, why='cellar to study: Europe argues'),
                   dict(take='t_garden', kind='dissolve', frames=4, why='study to garden: the stranger')],
            tween=dict(ones=True, face_frames=0, move_blend=6),
            motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
out = os.path.join(EP_DIR, 'film.json')
json.dump(film, open(out, 'w'), indent=1, ensure_ascii=False)
def station_frame(st):
    at = st['at']
    f = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    return f - st.get('lead', 0)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', len(A), 'acts,', len(sents), 'sentences')
print('take starts:', [(t['id'], station_frame(t['stations'][0])) for t in takes])
print('spans for make_places.py:', SPANS)

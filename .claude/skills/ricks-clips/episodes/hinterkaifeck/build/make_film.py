"""Writes episodes/hinterkaifeck/film.json. 4 places: snow/attic/barn/discovery.
Cast (export-locked puppets as sodder): farmer=Andreas, waitress=Viktoria/maids,
boy=young Caezilia/Josef, carrier_short=elder Caezilia, spy=unknown killer,
sergeant=Lorenz neighbour, lou/carrier_tall=search party, interpreter=official."""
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
SPANS = {'snow': [0, L[3] - 1], 'attic': [L[3], L[7] - 1],
         'barn': [L[7], L[9] - 1], 'discovery': [L[9], END - 1]}
print('spans:', SPANS, 'END', END)
def St(at, pos, aim, lens=None, subj='farmer', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_snow', place='snow', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='farmer', hold=0.3),
        St(['forest', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='spy', lead=3, hold=0.3, travel=0.8, **C),
        St(['bavaria', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_attic', place='attic', join_in='push', join_in_frames=6, stations=[
        St(['footsteps', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
        St(['newspaper', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9),
        St(['haunted', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_barn', place='barn', join_in='push', join_in_frames=6, stations=[
        St(['night', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
        St(['returns', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['josef', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='boy', lead=3, travel=1.0, **C)]),
    dict(id='t_discovery', place='discovery', join_in='push', join_in_frames=4, stations=[
        St(['smoke', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
        St(['neighbours', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9, **C),
        St(['century', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='spy', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
act('farmer', 0, pos=[-0.4, 0.35, 0], place='snow', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('spy', 0, pos=[2.2, 0.2, 0], place='snow', view='34', dir=-1, pose='m:idle/A', face='k:slyWink')
act('boy', 0, pos=[-2.0, 2.0, 0], place='snow', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[1.2, 2.2, 0], place='snow', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['footprints', 1], face='k:concentrate')
act('spy', ['forest', 1], pose='m:walk/A')
act('farmer', ['never', 1], face='k:think')
act('waitress', ['bavaria', 1], face='k:standard')
act('farmer', ['andreas', 1, -4], pos=[0.0, 1.2, 0], place='attic', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['andreas', 1, -4], pos=[0.8, 1.8, 0], place='attic', view='34', dir=-1, pose='m:idle/A', face='k:shocked')
act('boy', ['andreas', 1, -4], pos=[-1.5, 4.5, 0], place='attic', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['andreas', 1, -4], pos=[2.0, 3.4, 0], place='attic', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['andreas', 1, -4], pos=[3.5, 5.5, 0], place='attic', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('farmer', ['footsteps', 1], pose='m:inspect/A')
act('waitress', ['nobody', 1], face='k:shocked')
act('farmer', ['newspaper', 1], pose='m:inspect/A')
act('waitress', ['vanish', 1], face='k:surprised')
act('waitress', ['quits', 1], pose='m:walk/A', face='k:shocked')
act('waitress', ['arrives', 1], face='k:standard')
act('farmer', ['night', 1, -4], pos=[0.0, 1.2, 0], place='barn', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['night', 1, -4], pos=[0.8, 1.8, 0], place='barn', view='34', dir=-1, pose='m:idle/A', face='k:shocked')
act('boy', ['night', 1, -4], pos=[-1.5, 4.5, 0], place='barn', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['night', 1, -4], pos=[2.0, 3.4, 0], place='barn', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['night', 1, -4], pos=[3.5, 5.5, 0], place='barn', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('farmer', ['barn', 1], pose='m:walk/A')
act('spy', ['returns', 1], face='k:slyWink')
act('spy', ['killer', 1], pose='m:walk/A')
act('boy', ['josef', 1], face='k:sleepy')
act('spy', ['smoke', 1, -4], pos=[0.0, 1.2, 0], place='discovery', view='34', dir=1, pose='m:idle/B', face='k:slyWink')
act('sergeant', ['smoke', 1, -4], pos=[0.8, 1.8, 0], place='discovery', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', ['smoke', 1, -4], pos=[-1.5, 4.5, 0], place='discovery', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['smoke', 1, -4], pos=[2.0, 3.4, 0], place='discovery', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['smoke', 1, -4], pos=[3.5, 5.5, 0], place='discovery', view='34', dir=-1, pose='m:idle/C', face='k:concentrate')
act('spy', ['animals', 1], pose='m:walk/A')
act('sergeant', ['neighbours', 1], pose='m:inspect/A', face='k:shocked')
act('lou', ['bodies', 1], face='k:shocked')
act('interpreter', ['century', 1], face='k:think')
act('spy', ['footprints', 2], face='k:slyWink')
SUBJ = {'Footprints walk': 'farmer', 'It is March': 'farmer', 'Andreas Gruber hears': 'farmer',
        'He climbs up': 'farmer', 'Nobody is there': 'farmer', 'A Munich newspaper': 'farmer',
        'Nobody bought it': 'farmer', 'The house keys': 'waitress', 'The old maid': 'waitress',
        'On March thirty-first': 'waitress', 'That night': 'farmer', 'Not one returns': 'spy',
        'Inside the house': 'spy', 'For three days': 'spy', 'Someone feeds': 'spy',
        'Neighbours finally': 'sergeant', 'Six bodies': 'sergeant', 'A century later': 'spy'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'farmer')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
assert i == len(W), (i, len(W))
places = {
    'snow': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(footprints=fr('footprints', 1)), post=dict(dust=0.2)),
    'attic': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(footsteps=fr('footsteps', 1)), post=dict(dust=0.2)),
    'barn': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(barn=fr('barn', 1)), post=dict(dust=0.2)),
    'discovery': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(bodies=fr('bodies', 1)), post=dict(dust=0.2)),
}
film = dict(title='HINTERKAIFECK — THE FOOTPRINTS THAT NEVER WALK BACK', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'], post=dict(dof=0),
            camera_idea=dict(name='Footprints one way',
                why='Opens on footprints that walk from the forest to a Bavarian farmhouse and never walk back; closes a century later with them still pointing into the house.',
                signature='On "a century later" the camera holds wide on the empty farm.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['footprints', 1], amp=0.3)],
            fx=[dict(at=['footprints', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['haunted', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['century', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['footprints', 1], look='cold_blue'), dict(at=['footsteps', 1], look='cold_blue'),
                   dict(at=['night', 1], look='cold_blue'), dict(at=['smoke', 1], look='warm_up'),
                   dict(at=['century', 1], look='cold_blue')],
            camera_standard='fortress', camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_attic', kind='dissolve', frames=6, why='snow to attic: footsteps above'),
                   dict(take='t_barn', kind='dissolve', frames=6, why='attic to barn: the last night'),
                   dict(take='t_discovery', kind='dissolve', frames=4, why='barn to discovery: three days of smoke')],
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

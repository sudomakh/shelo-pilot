"""Writes episodes/kentucky/film.json. 4 places: porch/field/lab/sky.
Cast (export-locked puppets): waitress=Mrs Crouch, boy=grandson,
farmer=husband/taster, carrier_short=neighbour, spy=sceptic,
sergeant=doctor, lou/carrier_tall=tasters/neighbours, interpreter=scientist."""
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
SPANS = {'porch': [0, L[4] - 1], 'field': [L[4], L[7] - 1],
         'lab': [L[7], L[10] - 1], 'sky': [L[10], END - 1]}
print('spans:', SPANS, 'END', END)
def St(at, pos, aim, lens=None, subj='waitress', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_porch', place='porch', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='waitress', hold=0.3),
        St(['clear', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='boy', lead=3, hold=0.3, travel=0.8, **C),
        St(['kentucky', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_field', place='field', join_in='push', join_in_frames=6, stations=[
        St(['looks', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='waitress', lead=9, hold=0.3),
        St(['covers', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9),
        St(['god', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_lab', place='lab', join_in='push', join_in_frames=6, stations=[
        St(['taste', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='farmer', lead=9, hold=0.3),
        St(['microscopes', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, hold=0.2, travel=0.9, **C),
        St(['jelly', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
    dict(id='t_sky', place='sky', join_in='push', join_in_frames=4, stations=[
        St(['vultures', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
        St(['clear', 2], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='waitress', lead=3, hold=0.2, travel=0.9, **C),
        St(['never', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='spy', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
act('waitress', 0, pos=[-0.4, 0.35, 0], place='porch', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('boy', 0, pos=[2.2, 0.2, 0], place='porch', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', 0, pos=[-2.0, 2.0, 0], place='porch', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', 0, pos=[1.2, 2.2, 0], place='porch', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', ['meat', 1], face='k:shocked')
act('boy', ['snowing', 1], pose='m:walk/A', face='k:surprised')
act('waitress', ['soap', 1], pose='m:inspect/A')
act('waitress', ['looks', 1, -4], pos=[0.0, 1.2, 0], place='field', view='34', dir=1, pose='m:idle/B', face='k:shocked')
act('farmer', ['looks', 1, -4], pos=[0.8, 1.8, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:shocked')
act('boy', ['looks', 1, -4], pos=[-1.5, 4.5, 0], place='field', view='34', dir=1, pose='m:idle/A', face='k:surprised')
act('carrier_short', ['looks', 1, -4], pos=[2.0, 3.4, 0], place='field', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['looks', 1, -4], pos=[3.5, 5.5, 0], place='field', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('waitress', ['flakes', 1], face='k:shocked')
act('farmer', ['covers', 1], pose='m:inspect/A')
act('waitress', ['god', 1], face='k:think')
act('farmer', ['taste', 1, -4], pos=[0.0, 1.2, 0], place='lab', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('lou', ['taste', 1, -4], pos=[0.8, 1.8, 0], place='lab', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['taste', 1, -4], pos=[-1.5, 4.5, 0], place='lab', view='34', dir=1, pose='m:idle/A', face='k:concentrate')
act('carrier_tall', ['taste', 1, -4], pos=[2.0, 3.4, 0], place='lab', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['taste', 1, -4], pos=[3.5, 5.5, 0], place='lab', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('farmer', ['taste', 1], pose='m:inspect/A')
act('interpreter', ['microscopes', 1], pose='m:inspect/A', face='k:think')
act('spy', ['jelly', 1], face='k:slyWink')
act('sergeant', ['vultures', 1, -4], pos=[0.0, 1.2, 0], place='sky', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['vultures', 1, -4], pos=[0.8, 1.8, 0], place='sky', view='34', dir=-1, pose='m:idle/A', face='k:shocked')
act('lou', ['vultures', 1, -4], pos=[-1.5, 4.5, 0], place='sky', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['vultures', 1, -4], pos=[2.0, 3.4, 0], place='sky', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['vultures', 1, -4], pos=[3.5, 5.5, 0], place='sky', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('sergeant', ['vultures', 1], pose='m:walk/A')
act('waitress', ['clear', 2], face='k:think')
act('spy', ['never', 1], face='k:slyWink')
SUBJ = {'Meat falls': 'waitress', 'It is March': 'waitress', 'Mrs. Crouch': 'waitress',
        'Her grandson': 'boy', 'She looks up': 'waitress', 'Red flakes': 'waitress',
        'For several minutes': 'farmer', 'She and her husband': 'waitress',
        'Two brave men': 'farmer', 'They guess lamb': 'farmer',
        'Scientists preserve': 'interpreter', 'Some call it': 'interpreter',
        'One calls it': 'spy', 'A doctor blames': 'sergeant',
        'The sky stays': 'waitress'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'waitress')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
assert i == len(W), (i, len(W))
places = {
    'porch': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(meat=fr('meat', 1)), post=dict(dust=0.2)),
    'field': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(flakes=fr('flakes', 1)), post=dict(dust=0.2)),
    'lab': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(taste=fr('taste', 1)), post=dict(dust=0.2)),
    'sky': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(vultures=fr('vultures', 1)), post=dict(dust=0.2)),
}
film = dict(title='KENTUCKY MEAT SHOWER — MEAT FROM A CLEAR SKY', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'], post=dict(dof=0),
            camera_idea=dict(name='Meat from a clear sky',
                why='Opens on meat falling from a clear Kentucky sky in hand-long chunks; closes with the sky still clear and no certain answer.',
                signature='On "never gets a certain answer" the camera holds wide on the empty field.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['meat', 1], amp=0.3)],
            fx=[dict(at=['meat', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['snowing', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['never', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['meat', 1], look='warm_up'), dict(at=['flakes', 1], look='warm_up'),
                   dict(at=['taste', 1], look='cold_blue'), dict(at=['vultures', 1], look='warm_up'),
                   dict(at=['never', 1], look='cold_blue')],
            camera_standard='fortress', camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_field', kind='dissolve', frames=6, why='porch to field: red snow'),
                   dict(take='t_lab', kind='dissolve', frames=6, why='field to lab: they taste it'),
                   dict(take='t_sky', kind='dissolve', frames=4, why='lab to sky: the vultures')],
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

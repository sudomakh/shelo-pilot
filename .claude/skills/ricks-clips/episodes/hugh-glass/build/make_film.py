"""Writes episodes/hugh-glass/film.json. 4 places: prairie/camp/trail/river.
Cast: spy=Hugh Glass, sergeant=John Fitzgerald, boy=Jim Bridger,
farmer/lou/carriers=trappers, interpreter=fort trader, waitress=settler woman."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-hughglass'
W = json.load(open(os.path.join(EP, 'words.json')))
SEGS = json.load(open(os.path.join(EP, 'line_segs.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
SPANS = {'prairie': [0, 366], 'camp': [367, 525], 'trail': [526, 793], 'river': [794, END - 1]}
print('spans:', SPANS, 'END', END)
def St(at, pos, aim, lens=None, subj='spy', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_prairie', place='prairie', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', hold=0.3),
        St(['august', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='farmer', lead=3, hold=0.3, travel=0.8, **C),
        St(['grizzly', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_camp', place='camp', join_in='push', join_in_frames=6, stations=[
        St(['companions', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
        St(['rifle', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
        St(['kiowa', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='boy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_trail', place='trail', join_in='push', join_in_frames=6, stations=[
        St(['glass', 2], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
        St(['berries', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['thunder', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
    dict(id='t_river', place='river', join_in='push', join_in_frames=4, stations=[
        St(['there', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', lead=9, hold=0.3),
        St(['weeks', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, hold=0.2, travel=0.9, **C),
        St(['forgives', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='spy', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
# prairie: Glass wakes; trappers nearby; grizzly attack recalled
act('spy', 0, pos=[-0.4, 0.35, 0], place='prairie', view='34', dir=1, pose='m:idle/C', face='k:standard')
act('farmer', 0, pos=[2.2, 0.2, 0], place='prairie', view='34', dir=-1, pose='m:walk/A', face='k:standard')
act('waitress', 0, pos=[-2.0, 2.0, 0], place='prairie', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('carrier_short', 0, pos=[1.2, 2.2, 0], place='prairie', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', 0, pos=[-2.6, 4.2, 0], place='prairie', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('farmer', ['august', 1], pose='m:inspect/A', face='k:surprised')
act('spy', ['grizzly', 1], face='k:shocked')
act('farmer', ['grizzly', 1], face='k:think')
# camp: Fitzgerald and Bridger abandon him
act('sergeant', ['companions', 1, -4], pos=[0.0, 1.2, 0], place='camp', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('boy', ['companions', 1, -4], pos=[0.8, 1.8, 0], place='camp', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['companions', 1, -4], pos=[-1.5, 4.5, 0], place='camp', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['companions', 1, -4], pos=[2.0, 3.4, 0], place='camp', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['companions', 1, -4], pos=[-2.6, 3.2, 0], place='camp', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['companions', 1, -4], pos=[3.5, 5.5, 0], place='camp', view='34', dir=-1, pose='m:idle/C', face='k:standard')
act('sergeant', ['rifle', 1], pose='m:inspect/A', face='k:shocked')
act('boy', ['kiowa', 1], face='k:think')
act('sergeant', ['leave', 1], pose='m:walk/A', face='k:standard')
act('boy', ['leave', 1], pose='m:walk/A', face='k:standard')
# trail: Glass alone, crawling south
act('spy', ['glass', 2, -4], pos=[0.0, 1.2, 0], place='trail', view='34', dir=1, pose='m:idle/C', face='k:concentrate')
act('lou', ['glass', 2, -4], pos=[-2.4, 4.8, 0], place='trail', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['glass', 2, -4], pos=[2.4, 4.6, 0], place='trail', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['glass', 2, -4], pos=[-3.2, 2.8, 0], place='trail', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['crawling', 1], pose='m:walk/A', face='k:concentrate')
act('spy', ['berries', 1], pose='m:inspect/A', face='k:think')
act('spy', ['thunder', 1], pose='m:walk/A', face='k:standard')
# river/fort: raft, arrival, forgiveness
act('spy', ['there', 1, -4], pos=[0.0, 1.2, 0], place='river', view='34', dir=1, pose='m:walk/A', face='k:standard')
act('interpreter', ['there', 1, -4], pos=[0.8, 1.8, 0], place='river', view='34', dir=-1, pose='m:idle/B', face='k:concentrate')
act('lou', ['there', 1, -4], pos=[-1.5, 4.5, 0], place='river', view='34', dir=1, pose='m:idle/A', face='k:think')
act('carrier_tall', ['there', 1, -4], pos=[2.0, 3.4, 0], place='river', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['there', 1, -4], pos=[-2.8, 3.0, 0], place='river', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('waitress', ['there', 1, -4], pos=[3.2, 5.2, 0], place='river', view='34', dir=-1, pose='m:idle/B', face='k:standard')
act('sergeant', ['weeks', 1, -4], pos=[-0.8, 2.6, 0], place='river', view='34', dir=1, pose='m:idle/A', face='k:surprised')
act('boy', ['weeks', 1, -4], pos=[1.6, 2.8, 0], place='river', view='34', dir=-1, pose='m:idle/A', face='k:surprised')
act('interpreter', ['reaches', 1], face='k:shocked')
act('spy', ['forgives', 1], pose='m:idle/A', face='k:standard')
act('sergeant', ['forgives', 1], face='k:think')
act('boy', ['forgives', 1], face='k:think')
SUBJ = {'A man wakes': 'spy', 'It is August': 'farmer',
        'A mother grizzly': 'spy', 'His companions': 'sergeant',
        'Fort Kiowa sits': 'boy', 'Glass sets': 'spy',
        'He eats berries': 'spy', 'Thunder Butte': 'spy',
        'There he builds': 'spy', 'Six weeks later': 'interpreter',
        'Then Glass hunts': 'spy'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'spy')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
assert i == len(W), (i, len(W))
places = {
    'prairie': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(letters=fr('grizzly', 1)), post=dict(dust=0.2)),
    'camp': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(darkness=fr('rifle', 1)), post=dict(dust=0.2)),
    'trail': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(argues=fr('thunder', 1)), post=dict(dust=0.2)),
    'river': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(mother=fr('reaches', 1)), post=dict(dust=0.2)),
}
film = dict(title='HUGH GLASS — LEFT FOR DEAD, HE CRAWLED 200 MILES', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'], post=dict(dof=0),
            camera_idea=dict(name='The dead man who crawled home',
                why='Opens on a man waking alone in a bear hide on the prairie; closes on the same man forgiving the companions who left him.',
                signature='On forgives them both the camera holds wide on the fort yard.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.55, 2.6), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['grizzly', 1], amp=0.3)],
            fx=[dict(at=['grizzly', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['thunder', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['forgives', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['august', 1], look='warm_up'), dict(at=['rifle', 1], look='cold_blue'),
                   dict(at=['thunder', 1], look='warm_up'), dict(at=['reaches', 1], look='cold_blue'),
                   dict(at=['forgives', 1], look='cold_blue')],
            camera_standard='fortress', camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_camp', kind='dissolve', frames=6, why='Opens on a man waking alone in a bear hide; closes on forgiveness at the fort.'),
                   dict(take='t_trail', kind='dissolve', frames=6, why='Opens on a man waking alone in a bear hide; closes on forgiveness at the fort.'),
                   dict(take='t_river', kind='dissolve', frames=4, why='Opens on a man waking alone in a bear hide; closes on forgiveness at the fort.')],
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

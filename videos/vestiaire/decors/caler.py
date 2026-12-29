"""Cale sous-titres.txt sur la voix : python3 caler.py mots.json (horodatage mot à mot)."""
import json, re, sys, pathlib
d = pathlib.Path(__file__).parent; J = json.load(open(sys.argv[1])); J = J if isinstance(J, list) else J['words']
W = [w for w in J if w.get('type', 'word') == 'word' and not w['text'].startswith('[') and re.search(r'[\w%]', w['text'])]
W = [w for w in W if not w['text'].startswith('%')]
n = lambda s: re.sub(r'[^\w]', '', s.lower().replace('’', "'"))
TXT = """Si personne~n’a son manteau,|Léo lave|*TOUT !|10 invités,|10 manteaux…|*panne de courant !|Chacun attrape|un manteau|*au hasard.|Quelqu’un~*a le sien ?|Raté.|Raté.|Encore raté.|Plus qu’un…|*PERDU !|Revanche :|*10 000 invités !|Sur 10 000,|quelqu’un aura|*FORCÉMENT|le sien !|Tu paries|*avec lui ?|3…|2…|1…|Risque de perdre|à 10 invités :|36,8 %.|Et à 10 000 ?|*36,8 %|*aussi !|Pourquoi~*le même risque ?|Chacun a|1 chance|*sur 10 000.|Mais ils sont|*10 000 à essayer.|En moyenne,|*1 seul|retrouve le sien.|À 10|comme à 10 000.|Et ce 36,8 % ?|*Il cache un e !|L’exponentielle|se cachait|*dans le vestiaire !|Mais pourquoi e ?|*La réponse ?|À toi~*de la trouver !""".split('|')
i, R = 0, []
for s in TXT:
    k = [q for q in s.lstrip('*').replace('~', ' ').split() if re.search(r'\w', q)]
    for q in k:
        assert n(q) == n(W[i]['text']), (s, q, W[i]); a = W[i]; i += 1
        if q == k[0]: st = a['start']
    R.append([st, a['end'], s])
assert i == len(W), (i, len(W))
R[0][0] = 0
out = []
for j, (a, b, s) in enumerate(R):
    nx = R[j + 1][0] if j + 1 < len(R) else b + 1.6
    out.append(f'{a:.2f} {round(min(nx, b + .9), 2) - round(a, 2):.2f} {s}')
(d / 'sous-titres.txt').write_text('\n'.join(out) + '\n'); print('\n'.join(out))

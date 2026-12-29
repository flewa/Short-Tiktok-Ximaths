"""Cale sous-titres et animations sur la voix : python3 caler.py mots.json (horodatage mot à mot).
Écrit sous-titres.txt et les instants K de assets/film.js. « @nom » devant un groupe = instant d'animation."""
import json, re, sys, pathlib
d = pathlib.Path(__file__).parent; J = json.load(open(sys.argv[1])); J = J if isinstance(J, list) else J['words']
W = [w for w in J if w.get('type', 'word') == 'word' and not w['text'].startswith('[') and re.search(r'\w', w['text'])]
n = lambda s: re.sub(r'[^\w]', '', s.lower())
TXT = """Si Mamie~gagne son pari,|Léo finit|@poulet*en POULET !|@course Léo court|10 kilomètres|@min50*en 50 minutes,|sans s’arrêter.|Il sprinte,|@traine il traîne,|@chien*un chien|*le poursuit…|@pari Mamie parie :|quelque part,|il a couru|@km1*1 kilomètre|en 5 minutes|@pile*PILE.|@verif On vérifie ?|@km5 5 minutes 45.|@km4 4 minutes 55.|@km0 4 minutes 05.|@jamais*Jamais~5 minutes !|@gagne*Léo a gagné !|@sauf Sauf que…|qui t’oblige|à partir~*d’une borne ?|@decale Décale|*le départ.|@lent Trop lent…|@rapide trop rapide…|@entre donc entre~les deux :|@pile5*5 minutes PILE !|@perdu*PERDU !|@double Mamie double|*la mise :|@km3 3 kilomètres|@min15*en 15 minutes~pile !|Tu paries|*avec elle ?|@d3 3…|@d2 2…|@d1 1…|@r1445*14 minutes 45.|@partout*PARTOUT !|@pourquoi Pourquoi~1 kilomètre marche,|*et pas 3 ?|@dix 10 morceaux de 1|remplissent|*la course.|@trois Mais avec 3,|@reste il reste~*1 kilomètre…|@retard et le retard|*se cache dedans !|@deux5 Et 2 kilomètres~et demi,|*ça marche ?|@toi À toi|*de trouver !""".split('|')
i, R, K = 0, [], {}
for s in TXT:
    m = re.match(r'@(\w+?)(?=[ *])\s?', s); s0 = s[m.end():] if m else s
    for j, q in enumerate([q for q in s0.lstrip('*').replace('~', ' ').replace('*', '').split() if re.search(r'\w', q)]):
        assert n(q) == n(W[i]['text']), (s, q, W[i]['text']); a = W[i]; i += 1
        if j == 0: st = a['start']
    if m: K[m[1]] = round(st - .04, 2)
    R.append([st, a['end'], s0])
assert i == len(W), (i, len(W))
R[0][0] = 0; K['fin'] = round(R[-1][1] + 3.5, 1); out = []
for j, (a, b, s) in enumerate(R):
    nx = R[j + 1][0] if j + 1 < len(R) else b + 1.2
    out.append(f'{a:.2f} {round(min(nx, b + .9), 2) - round(a, 2):.2f} {s}')
(d / 'sous-titres.txt').write_text('\n'.join(out) + '\n'); print('\n'.join(out))
f = d.parent / 'assets/film.js'; s = f.read_text(); s, c = re.subn(r'const K = \{.*?\};', 'const K = { ' + ', '.join(f'{k}: {v}' for k, v in K.items()) + ' };', s); assert c == 1; f.write_text(s)
h = d.parent / 'index.html'; p = h.read_text(); D = K['fin']
p = re.sub(r'(data-composition-id="main" data-start="0" data-duration=")[\d.]+', rf'\g<1>{D}', p); p = re.sub(r'const D = [\d.]+', f'const D = {D}', p)
p = re.sub(r'(id="t-cta"[^>]*?data-start=")[\d.]+(" data-duration=")[\d.]+', rf'\g<1>{K["toi"]}\g<2>{round(D - K["toi"], 2)}', p); p = re.sub(r'(id="musique"[^>]*?data-duration=")[\d.]+', rf'\g<1>{D}', p); h.write_text(p); print(K)

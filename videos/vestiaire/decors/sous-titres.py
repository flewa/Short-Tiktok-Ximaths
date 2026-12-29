"""Écrit les sous-titres de sous-titres.txt dans index.html (début, durée, texte ; * = couleur, ~ = retour à la ligne)."""
import re, pathlib
d = pathlib.Path(__file__).parent; h = d.parent / 'index.html'; out = []
for i, l in enumerate(x for x in (d / 'sous-titres.txt').read_text().splitlines() if x.strip()):
    a, n, s = l.split(' ', 2)
    sp = ''.join(f'<span class="l{" c" if q.startswith("*") else ""}">{q.lstrip("*")}</span>' for q in s.split('~'))
    out.append(f'      <div id="s{i:02d}" class="cap clip" data-start="{float(a):g}" data-duration="{float(n):g}" data-track-index="2">{sp}</div>')
s = h.read_text(); s = re.sub(r'(<!-- sous-titres -->\n).*?(      <!-- /sous-titres -->)', lambda m: m[1] + '\n'.join(out) + '\n' + m[2], s, flags=re.S); h.write_text(s); print(len(out), 'sous-titres')

"""Construye words.txt: palabras válidas para la prueba de letras.

Fuentes:
  - Lemario de la RAE (DLE), vía github.com/javierarce/palabras (listado-general.txt)
  - Frecuencias de Wikipedia en español, vía github.com/IlyaSemenov/wikipedia-word-frequency
    (results/eswiki-2022-08-29.txt). Aportan plurales, femeninos y conjugaciones.
  - Filtro ortográfico (npm an-array-of-spanish-words) para quitar de la lista de
    Wikipedia nombres propios y palabras extranjeras.

Uso: python3 scripts/build_words.py LEMARIO.txt ESWIKI.txt FILTRO.json salida.txt
"""
import json, sys, unicodedata

MIN_WIKI = 20          # apariciones mínimas en Wikipedia
MIN_LEN, MAX_LEN = 3, 9

def norm(w):
    w = w.strip().lower().replace('ñ', '\0')
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')
    return w.replace('\0', 'ñ')

def ok(w):
    return MIN_LEN <= len(w) <= MAX_LEN and all('a' <= c <= 'z' or c == 'ñ' for c in w)

lemario, eswiki, filtro, out = sys.argv[1:5]
disp = {}  # forma normalizada -> forma con acentos para mostrar
rae = set()
for l in open(lemario, encoding='utf-8'):
    o = l.strip().lower(); n = norm(o)
    if ok(n):
        rae.add(n); disp.setdefault(n, o)
spell = {norm(w) for w in json.load(open(filtro, encoding='utf-8'))}
wiki = set()
for line in open(eswiki, encoding='utf-8'):
    w, _, c = line.rpartition(' ')
    if int(c) < MIN_WIKI:
        break
    n = norm(w)
    if ok(n) and n in spell:
        wiki.add(n); disp.setdefault(n, w)
words = sorted(rae | wiki)
# una línea por palabra: "normalizada" o "normalizada acentuada"
lines = [n if disp.get(n, n) == n else f'{n} {disp[n]}' for n in words]
open(out, 'w', encoding='utf-8').write('\n'.join(lines))
print(f'RAE: {len(rae)}  Wikipedia: {len(wiki)}  total: {len(words)}', file=sys.stderr)

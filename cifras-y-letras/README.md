# Cifras y letras

Versión digital del concurso de TVE. Es una sola página HTML sin dependencias de compilación. Se juega en el celular.

## Modos

- **Solo:** práctica de letras o de cifras.
- **Duelo en el mismo teléfono:** dos jugadores, por turnos, con las mismas letras y números.
- **Duelo en línea:** con código de partida. Funciona solo dentro de Claude (usa su capacidad de sala en vivo). En otro hosting, la opción aparece desactivada.

## Pruebas

- **Letras:** salen 9 letras al azar, siempre con al menos una palabra de 6 o más. Se tienen 45 segundos para formar la palabra más larga. Al final se ven las mejores palabras posibles, cada una con enlace a su definición en el diccionario de la RAE y a Wikipedia.
- **Cifras:** salen seis números y un objetivo entre 101 y 999. Con «Nuevo cálculo» vuelves a los seis números sin perder tu mejor resultado, que es el que cuenta al final.

## Diccionario (`words.txt`)

Hay una palabra por línea. Si la palabra lleva acentos, la línea trae la forma sin acentos y después la forma con acentos, separadas por un espacio. Se genera con `scripts/build_words.py` a partir de tres fuentes:

1. **Lemario de la RAE:** [javierarce/palabras](https://github.com/javierarce/palabras), `listado-general.txt`.
2. **Wikipedia en español:** [IlyaSemenov/wikipedia-word-frequency](https://github.com/IlyaSemenov/wikipedia-word-frequency), `results/eswiki-2022-08-29.txt`. Se toman las palabras con 20 o más apariciones, que aportan plurales, femeninos y conjugaciones.
3. **Filtro ortográfico:** [an-array-of-spanish-words](https://www.npmjs.com/package/an-array-of-spanish-words). Quita de la lista de Wikipedia nombres propios y palabras extranjeras.

```
python3 scripts/build_words.py listado-general.txt eswiki-2022-08-29.txt index.json words.txt
```

## Correr en local

```
python3 -m http.server
```

Después abre http://localhost:8000. La página carga `words.txt` con `fetch`, así que no funciona abriendo el archivo directamente.

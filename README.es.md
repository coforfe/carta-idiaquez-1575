# Carta en cifra de Juan de Idiáquez a Diego de Zúñiga, Génova, 20 de septiembre de 1575

*Archivo General de Simancas, Estado, legajo 1405 (Génova), pieza 119.*

[English](README.md)

**Forma parte de la serie [Cartas en cifra](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1575-idiaquez).**

| | |
|:--|:--|
| **Pieza** | EST,LEG,1405,119, [PARES 3661947](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3661947): «Copia de carta cifrada de Juan de Idiáquez Olazábal, embajador de España en Génova, a Diego de Zúñiga», 1575-09-20 |
| **Descifrado de la época** | No se conserva con ella (imágenes 1-4 miradas; búsquedas en PARES) |
| **Clave** | La de la carta de Diego de Zúñiga del 3 de octubre de 1575, de París (Cyphersolver, `targets/zuniga1575`), usada sin cambios |
| **Grupos copiados** | 685, en 24 renglones y 3 de posdata |
| **Palabras** | 324 (27 sin leer) |
| **Seguras con la clave publicada** (copia v3) | 228 (70,4 %) |
| **Con la regla de la clave y «1x» = V.m.** (copia v3) | 268 (82,7 %) |
| **Aviso en Cyphersolver** | [#5959](https://github.com/dbourdeau/cyphersolver/issues/5959) |

## Lo que dice

Lectura con la clave; entre corchetes, lo que no sale de ella. «[—]» es un grupo o una palabra sin leer.

> Con desseo espero [—]s de V.m. por saber en particular lo que [—]. Lo que puedo dezir de aquí es que, andando en estas pláticas del promisso, los de fuera, por mar y tierra, dando caça a [—]s de la república que venían de Córcega con infantería, han tomado la Especie [La Spezia] y Portovénere. Assí que queda en este estado, y la gente deste pueblo muy sentada. [—] que la [—] [—] que estava en Lombardía levantada para [—] despedida de su [—], ya sentada al de los viejos, haga estos efectos, haziendo de parte destos nobles y todos los [—]s buenos para que suspendan los viejos las armas mientras tractamos del acomodamiento. No sé si seremos parte para recabarlo dellos.
>
> Sé dezir a V.m. que esto sí se publica por todas partes, y han nombrado personas para embiar a [—] al [—] y [—] y a todos los potentados de [—] para pedir socorro y ayuda; y no sé a Francia: a lo menos en público no lo han nombrado, si [—] se ha platicado y tractado dello, y por algunos estorvado [—] este disignio. Con todo esto, entiendo que por indirectas lo havrán [—]. Hállome en medio [de] estos trabajos, como V.m. podrá considerar, sin [—] de [—] [—] de [—] [—].
>
> A V.m. suplico se tenga cuenta con [—], y pláticas de lo de allá, y me dé siempre aviso; que para solo este efecto, y dar cubierta a la que con esta va del señor [don] Juan para V.m., se despacha este correo de aquí a León, con orden que den de allá se haga esta [—] diligencia hasta París. Del [—] del qual, y de todo lo demás, me mandará V.m. avisar siempre. [Nuestro Señor] guarde… De Génova, a 20 de septiembre 1575.
>
> [Posdata] Por el despacho que aquí va del señor [don] Juan entenderá V.m. la resolución que ha tomado y lo que [—] esse rey. Suplico a V.m. me avise cómo lo havrá él recibido, y lo demás que a esto tocare.

**En resumen.** Idiáquez, embajador de Felipe II en Génova, escribe a Diego de Zúñiga, embajador en París. Mientras se negocia el «compromiso» para acabar con la guerra civil de Génova, los de fuera han tomado La Spezia y Portovenere, cazando barcos de la república que traían infantería de Córcega. La república ha nombrado enviados para pedir socorro a varios príncipes de Italia; a Francia, al menos en público, no. Idiáquez pide avisos de París y despacha este correo hasta Lyon para que lleve una carta de don Juan de Austria a Zúñiga.

- **Quién escribe y a quién:** Juan de Idiáquez (1540-1614), embajador en Génova, a Diego de Zúñiga, embajador en París. Lo dicen la ficha de PARES y la nota del dorso.
- **Qué les preocupaba:**
  - La guerra civil de Génova de 1575, entre los «nobles viejos» (los de fuera) y los «nuevos», que tenían la ciudad.
  - Que la república buscara ayuda fuera, sobre todo en Francia.
- **Contexto:**
  - Felipe II mediaba en ese conflicto con el duque de Gandía e Idiáquez. Así lo describen las fichas de PARES de sus cartas al rey (EST,LEG,1407,107-140, agosto-octubre de 1575) y nuestra [carta de Gandía de 1575](https://github.com/coforfe/carta-gandia-1575).
  - Zúñiga e Idiáquez ya se escribían sobre lo que Francia pensaba hacer en Génova (EST,LEG,1407,34 y 111, mayo y agosto de 1575, según PARES).

## Qué está comprobado, qué es inferido y qué no está verificado

**Comprobado** (visto en el visor de PARES el 1-1-2027, o medido aquí y repetible):
- La imagen 1 tiene 24 renglones de cifra, la fecha en claro (con «Paris» tachado y «genoua» encima) y 3 renglones más de cifra. Al dorso dice: «Copia de carta que don Ju.º de Idiaq[ue]z escrivio a don Diego de Çuñiga… De Genova a 20 de sept.e 1575». No lleva descifrado.
- La clave de la carta de Zúñiga de 1575, tal como está publicada, lee esta carta.
  - Prueba de control (`resultados/prueba_control_v2.txt`): 86,1 % de los grupos tienen valor en la clave. El parecido con el castellano de la época, medido en log-probabilidad por letra (más cerca de cero es mejor), es −2,843. Con 200 claves barajadas, el mejor resultado es −2,875 y la mediana −3,088. Con los grupos desordenados, −3,167.
  - Pasa, pero **con poco margen**: la clave real queda solo 0,032 por encima de la mejor de las 200 barajadas (−2,843 frente a −2,875). Esta prueba sola no bastaría para dar la clave por buena. Lo que más pesa es que sale castellano de corrido: «han tomado la Especie y Portovenere», «mientras tractamos del acomodamiento», «suplico a V.m. me avise cómo lo havrá él recibido».
- Recuento por palabras enteras (`resultados/recuento_v3.txt`): 228 de 324 palabras seguras con la clave publicada (70,4 %). Con la copia v2 eran 225; la v3 lee tres *los* más (ver abajo). Con la v3 la prueba de control sigue pasando: −2,837 frente a −2,876 de la mejor barajada (`resultados/prueba_control_v3.txt`).

**Inferido** (con su motivo):
- 40 palabras más (268, el 82,7 %) salen con la regla publicada de la propia clave, con tres valores de la tabla de París y con «1x» = V.m. La regla es: el signo da la consonante, la marca da la vocal, una raya que cruza añade r, una raya debajo añade l y dos puntos anulan el signo. Los tres valores son `i` = zi, `go` = qual y `o.`. Así salen, por ejemplo, `h` = y, `f` = v y `n'` = ba.
  - «1x» se propuso con los renglones 01-18 y se comprobó en los apartados: encaja en los 5 casos (`resultados/reserva.md`).
- `[67]` = don («del señor [67] Juan»). Solo sale en la parte apartada; no se cuenta.
- Los números con raya encima son palabras del nomenclátor que la clave publicada no trae: 15, 71, 78, 80, 83 con un 2 encima, 92, 93 y 94.
- 19 palabras no coinciden letra a letra. Unas son deslices del que cifró o de nuestra copia: *partos* por *partes*, *levntada*, *diligenca*, *travijos*. Otras son signos que aquí parecen valer otra cosa. Los volvimos a mirar en la imagen el 1-1-2027, a petición del [aviso #5959](https://github.com/dbourdeau/cyphersolver/issues/5959):
  - **`pb` = *los*.** Las tres veces, el palo de la p acaba en una raya que lo cruza por debajo. Es el `p_b` de la clave, que ya vale *los*. La copia v3 lo corrige (`transcripcion/decisiones_v3.tsv`), y así se leen tres palabras más.
  - **El signo de *demás*.** Lo habíamos copiado `o-'`, pero es una o lisa con una raya suelta encima, sin la barra horizontal de la o en forma de sigma que tiene `o-'` (compárese «Es o-'», *Juan*, renglón 22). La v3 lo copia `o'`. La clave no trae `o'`, así que *demás* (dos veces) sigue como hueco. Por el sentido valdría *mas*, como `M'` en la clave.
  - **`v` sola** (*desseo, medio, correo*). Tiene un trazo largo que entra por la izquierda y no lleva lazo arriba; `v+` y `v'` sí lo llevan. Puede ser otro signo. Por el sentido vale *o* las tres veces, a final de palabra, pero ningún pasaje de la época lo apoya: en la carta de Zúñiga no sale, y allí la *o* es el `13`. Siguen como huecos.

**NO VERIFICADO:**
- La toma concreta de Portovenere solo la hemos visto en la carta. Lo demás encaja con el [Dizionario Biografico de Treccani](https://www.treccani.it/enciclopedia/giovanni-andrea-doria_%28Dizionario-Biografico%29/), consultado el 1-1-2027: los nobles viejos abrieron la guerra en Finale el 12 de septiembre de 1575, con Juan Andrea Doria al mando, y ocuparon la costa de Levante; Doria llegó con sus galeras al golfo de La Spezia. También cuenta que los viejos contrataron infantería que el gobernador de Milán había licenciado, lo que puede explicar el pasaje de la gente «que estava en Lombardía levantada» (inferido).
- Las 27 palabras sin leer, y qué son los números del nomenclátor.
- No hay descifrado de la época con el que comparar.
- **No está impresa en Pacini.** A. Pacini (ed.), *Fonti spagnole sulla crisi genovese del 1575* (Génova, Società Ligure di Storia Patria, 2020), no trae esta carta. Lo comprobó el 1-1-2027 el hilo de Londres de este mismo trabajo, leyendo los dos volúmenes en línea ([vol. 1 en Zenodo](https://zenodo.org/records/14530389), CC BY 4.0; los dos en storiapatriagenova.it, *Fonti* XXX). La única pieza de Génova del 20 de septiembre de 1575 que trae es la n.º 185 (Morone a don Juan de Austria, Estado 1067, f. 100). «1405, f. 119» no aparece.
- Cyphersolver cuenta **260 de 325 (80,0 %)** con la copia v2 ([aviso #5959](https://github.com/dbourdeau/cyphersolver/issues/5959)). Da como huecos las seis «1x» = V.m., porque salen del sentido, y cuenta «nobles y» como dos palabras. Con la v3 y esa misma regla serían 263 de 325 (80,9 %), según nuestra cuenta.
- Nadie con formación en paleografía ha revisado la copia ni la lectura.

## La clave y cómo se aplicó

Cada signo es una consonante y la marca que lleva detrás dice la vocal: `'` a, `+` e, `.` i, `b` o, `s` u (en esta mano, la `s` es un lacito como una e). Ejemplo, renglón 05:

| `s'` | `2` | `eb` | `3'` | `8b` | `4'` | `v+` | `a+` | `9.` | `r` | `h` | `#b` | `eb` | `f+` | `2+` | `c+` |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| ha | n | to | ma | do | la | es | pe | ci | e | y | por | to | ve | ne | re |

*han tomado la Especie y Portovenere.*

La tabla la sacamos en diciembre de 2026 de la carta de Zúñiga a don Juan de Austria del 3 de octubre de 1575 (BNE, Mss/783), que conserva su texto en claro de la época, y Cyphersolver la revisó (aviso #3978).

Pasos:
1. Escribir el protocolo antes de aplicar ninguna clave (`resultados/protocolo.md`, commit d8ec3a2).
2. Copiar los signos por su forma, en la notación de la carta de París (`transcripcion/cifra_v1.txt`, commit 8980ec2). **No es una copia a ciegas**: quien copiaba conocía la clave de París.
3. Aplicar la clave sin cambios.
4. Corregir 6 signos volviendo a mirar la imagen, por la forma (`transcripcion/decisiones_v2.tsv`). Después, 5 más (copia v3, `transcripcion/decisiones_v3.tsv`), a petición del aviso #5959.
5. Contar.

## Archivos
- `transcripcion/`: copias v1, v2 y v3, notación, decisiones y reparto en palabras (`palabras.tsv` para la v2, `palabras_v3.tsv` para la v3).
- `analisis/`: `aplicar.py`, `prueba_control.py`, `corregir.py` y `recuento.py`. Se ejecutan con `python3 -I analisis/<programa>.py . v3` (o `v2`). La clave (`cs_key.tsv`) y la carta de control no van en el repositorio: están en Cyphersolver, commit 9576ca9 (ver `datos/PROCEDENCIA.md`).
- `resultados/`: protocolo, salidas, prueba de control, recuento y parte apartada.
- No se ha descargado ninguna imagen: todo se ha mirado en el visor de PARES.

## Trabajo de otras personas
- La clave está en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), `targets/zuniga1575`. La hicimos nosotros con Claude Code, y la revisaron los responsables de Cyphersolver.
- Cyphersolver, catálogo 754 (embajada de España en Génova): ya enumeraba esta pieza entre 26. La carpeta `targets/genova1580/idiaquez1577` la da por «no abierta».
- No hemos encontrado ninguna lectura anterior de esta carta.

## Licencia
Textos y tablas: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Código: MIT (`LICENSE`). Imágenes: Ministerio de Cultura, Archivo General de Simancas, vía PARES.

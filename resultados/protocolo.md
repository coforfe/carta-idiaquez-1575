# Protocol, written before any key is applied to the copy (1 January 2027)

Piece: AGS, EST,LEG,1405,119 (PARES 3661947), Juan de Idiáquez to Diego de Zúñiga, Genoa, 20 September 1575. No decipherment of the time was found (images 1-4 viewed; PARES searched for the names and the date).

## The copy

- Hand copy from the PARES viewer, image 1, one group per space, in the shape notation of the Paris 1575 project (`analisis/protocolo_transcripcion.md` there), restated in `transcripcion/notacion.md`.
- 24 body lines (`01`-`24`) and 3 lines after the date in clear (`P1`-`P3`). `?` after a group = doubtful copy.
- **Not blind.** The copyist (Claude) knows the Paris 1575 key and read a few groups of line 1 with it while measuring the page. The copy is committed before any script applies a key. Later corrections are made only on the image, by shape, with the reason written down.

## Test 1: the Paris 1575 key, unchanged

- Key: Cyphersolver `targets/zuniga1575/key.tsv`, commit `9576ca9`, as published. Exact labels only; `null` signs give nothing; a label not in the key is a hole. Doubtful groups are looked up without the `?`.
- Measures:
  - **M1**: share of groups that have a value in the key.
  - **M2**: mean log-probability per letter of the output under a letter-trigram model of Spanish (add-one smoothing). The model is trained on our readings of four other letters of 1571-1585 (Oviedo 1571, Rome 1573, Gandía 1575, Olivares 1585), none written in this key. Letters are normalised: lower case, no accents, ç→c, v→u, y→i, h dropped.
- Controls:
  - **negative**: 200 keys with the same labels and their values shuffled (seed 1575), applied to the same copy;
  - **weak negative**: the real key on the copy with the order of the groups shuffled (seed 1575);
  - **positive**: the real key on Cyphersolver's copy of the Zúñiga letter of 2 October 1575 (`targets/zuniga1575/transcription.txt`), whose reading is known.
- **Passes** if M2 of the real key is above all 200 shuffled keys and above the shuffled-order control, **and** M1 ≥ 50 %.
- **Refuted** if M2 falls inside the range of the shuffled keys, or M1 < 30 %.

## If test 1 fails

The other Spanish syllabic keys of the same years are tried in this order, each unchanged: Gandía 1575 (Genoa; `CartaGandia1575/analisis/tabla_gandia_1575.py`), then Rome 1573 (`CartaRoma1573`). Their notation differs from the copy's, so a mapping from shapes to their labels is written and committed before each one is applied. Same measures and thresholds.

## Values not in the key

- Values for groups that the key does not give are proposed **only from lines 01-18**.
- Reserve, not used to propose values: lines **19-24 and P1-P3**. Before looking at the reserve output, the list of new values and where they occur in the reserve is written down. Then each occurrence is judged: does it give a Spanish word in context?
- New values count only in a separate figure, never in the strict count.

## Count

Whole words. A word is sure only if every group in it has a value in the published key, no group is doubtful, and the letters make the word. Figures: (a) strict, key as published; (b) with new values checked in the reserve.

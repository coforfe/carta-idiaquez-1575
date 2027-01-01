# Sources

## The piece (viewed only; no image downloaded)

- AGS, Estado, legajo 1405, no. 119. PARES description 3661947, https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3661947. Images 1-4 (dbCode 27740418-27740421), viewed in the PARES viewer on 1 January 2027.
- PARES title: «Copia de carta cifrada de Juan de Idiáquez Olazábal, embajador de España en Génova, a Diego de Zúñiga», 1575-09-20, Genoa. 1 document, folio, 2 leaves.
- Endorsement (image 4): «Copia de carta que don Ju.º de Idiaq[ue]z escrivio a don Diego de Çuñiga… De Genova a 20 de sept.e 1575».

## Earlier work searched (1 January 2027)

- Cyphersolver code search for "1405,119" and 3661947: only `docs/solve/754.html` (catalogue 754, Genoa embassy, 26 items), `targets/genova1580/idiaquez1577/NOTES.md` ("not opened in this round") and lists under `research/`. No folder in `targets/`, no issue or pull request.
- PARES full-text searches for Idiáquez with Zúñiga, 1575, and "descifrado Idiáquez": no decipherment of this letter. PARES records 3661927-3661967 were looked at one by one: nothing else in legajo 1405 near no. 119 is a decipherment.
- Outside Cyphersolver and PARES: not searched.

## The key tried first

- Cyphersolver `targets/zuniga1575/key.tsv`, commit 9576ca9d11d31b2861258994e354c2aa4f1b8cfa, SHA-256 e72651b70561383509b9498bf0441c85fbcb2e15e425932fb4ccdf1b62d6bf45 (local copy in `datos/ajenos/zuniga1575/cs_key.tsv`, not in git). Built by Carlos Ortega (coforfe) with Claude Code from Zúñiga's letter of 3 October 1575 and its text of the time (BNE Mss/783), issue #3978; reviewed by Cyphersolver.
- Same commit: `transcription.txt` (positive control), SHA-256 0ecafc6ba44f3801c4b88c799ce6859aa1031d0c31aa7940e49763e6a929de90.

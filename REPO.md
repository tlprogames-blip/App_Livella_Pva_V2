# Come è organizzata questa repository

Qui c'è **tutto** Donkey Level: il sorgente, gli strumenti, le prove, i documenti, le versioni passate
e i file che GitHub Pages pubblica su <https://tlprogames-blip.github.io/App_Livella_Pva_V2/>,
da cui il telefono installa e aggiorna l'app.

## I file pubblicati (non spostarli)

GitHub Pages pubblica la **radice** del ramo `main`. Questi 7 file devono restare nella radice
con questi nomi, altrimenti l'app installata non si aggiorna più:

`index.html` · `sw.js` · `manifest.webmanifest` · `icon-192.png` · `icon-512.png` · `icon-maskable-192.png` · `icon-maskable-512.png`

Sono **copie identiche** di quelli in `release/`. `node tools/check-pages.mjs` lo controlla.
Il file vuoto `.nojekyll` dice a GitHub Pages di pubblicare i file così come sono.

## Il resto

| Cartella o file | Che cos'è |
|---|---|
| `src/` | il sorgente (`template.html`, `pwa/`, `assets/`, `fonts/`) |
| `tools/` | `build.mjs`, `verify-release.mjs`, `check-pages.mjs` e altri strumenti |
| `tests/` | prove dei calcoli (Node) e `ui/` prove nel browser (Python + Playwright) |
| `release/` | i 7 file della versione attuale, prodotti dalla build |
| `archivio/` | i file ufficiali delle versioni passate (V1.0–V1.10), da non modificare |
| `docs/` | ricerca su Mapbox, schermate, verbali delle prove |
| `DonkeyLevel_V2.0.html` | il file ufficiale della versione attuale (stabile) (= `release/index.html`) |
| `SHA256SUMS.txt` | le impronte che congelano le versioni consegnate |
| `CHANGELOG.md`, `RIEPILOGO_PASSAGGIO_V1.7.1.md`, `RIPARTIRE_QUI.md`, `PROJECT_STATE.md`, `README.md`, `FILES.md`, `STORICO_VERSIONI.md` | i documenti (`CHANGELOG.md` arriva alla V2.0, il riepilogo alla V1.7.1, gli altri alla V1.7) |

## Controlli

Dalla radice: `node tools/verify-release.mjs`, `node tools/build.mjs --check`, `node tests/run-all.mjs`,
`node tools/check-pages.mjs`. Gli stessi partono da soli su GitHub a ogni modifica
(scheda **Actions**, file `.github/workflows/controlli.yml`).

## Pubblicare una versione nuova

1. Lavora su un ramo, non su `main`: `main` è l'app viva.
2. Segui `RIEPILOGO_PASSAGGIO_V1.7.1.md` §2.3: il vecchio file ufficiale va in `archivio/`, si modifica solo `src/`,
   `node tools/build.mjs`, si copiano i 7 file in `release/` **e nella radice**, si cambia il nome della cache in `sw.js`.
3. Quando i controlli sono verdi, unisci il ramo in `main`: in qualche minuto GitHub Pages pubblica e il telefono
   si aggiorna alla seconda apertura dell'app.

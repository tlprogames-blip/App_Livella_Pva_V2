# Elenco dei file e delle risorse necessarie (FILES.md)

Tutto ciò che serve per **eseguire** l'app, per **ricostruirla** e per **verificarla**. Le impronte (SHA-256) di ogni file congelato sono in `SHA256SUMS.txt`.
**File ufficiale della versione 1.2: `CiuchinoLevel_V1.2.html`.** (La V1.0 e la V1.1 ufficiali sono conservate intatte in `archivio/`.)

---

## 1. Per eseguire l'app

### 1.1 Un file solo: `CiuchinoLevel_V1.2.html` (390.619 byte)
È l'app completa e autosufficiente: pagina, stile, programma, i tre caratteri, la piccola icona della linguetta e il raglio sono **dentro il file**.
Servito da un indirizzo **https** funziona e dà accesso ai sensori. Da solo **non** si può installare come app né usare senza rete (mancano manifest, icone e service worker: i collegamenti a quei file danno solo errore 404, senza danni).
Aperto come file dal telefono (`file://`) si apre, ma **Chrome non dà i sensori**.

### 1.2 Pacchetto completo: i 7 file di `release/`, **tutti nella stessa cartella**

| File | Byte | A che cosa serve | Se manca |
|---|---|---|---|
| `index.html` | 390.619 | l'app (identica al file ufficiale) | l'app non c'è |
| `sw.js` | 1.589 | service worker: tiene l'app in memoria (uso senza rete) e la aggiorna; il nome della sua cache cambia a ogni versione (`camper-in-piano-v1.2`) | niente uso senza rete; il pannello «Installa come app» lo segnala |
| `manifest.webmanifest` | 706 | nome, colori, a schermo intero, elenco icone | Chrome non propone l'installazione |
| `icon-192.png` | 91.662 | icona «any» 192×192 | installazione impossibile (serve un'icona da almeno 192) |
| `icon-512.png` | 535.628 | icona «any» 512×512 | avviso: schermata di avvio |
| `icon-maskable-192.png` | 48.996 | icona adattiva Android 192×192 | avviso: icona piccola su fondo bianco |
| `icon-maskable-512.png` | 279.721 | icona adattiva 512×512; anche `apple-touch-icon` | come sopra |

Per pubblicarla: copiare questi 7 file, già estratti, nella stessa cartella di un sito https (il proprio hosting o GitHub Pages). Funziona anche in una sottocartella (percorsi relativi).
Il nome `index.html` non si cambia (lo usano manifest e service worker).

---

## 2. Risorse esterne durante l'esecuzione: **nessuna**

* Nessuna CDN, nessun carattere o script scaricato da altri siti, nessuna API, nessun server proprio, nessun account, nessuna statistica.
* L'unica rete usata è il download dei file dell'app dal sito in cui li hai pubblicati (e solo finché il service worker non li ha in memoria).
* **Incorporato nel file:** caratteri *Barlow* 400 e 600 e *Barlow Condensed* 700 (solo latino, woff2 in base64), favicon 64 px, raglio (mp3 in base64).
* **Dati dell'utente:** restano nel telefono, in `localStorage` (chiave `camper-in-piano.v1`). Copia di sicurezza: testo da copiare/incollare nell'app.

---

## 3. Requisiti dell'ambiente di esecuzione

* **Browser:** Chrome su Android, aggiornato (il codice descrive il comportamento di Chrome 121 o più recente per i permessi dei sensori). La pagina deve essere in **contesto sicuro** (https oppure `http://localhost`) e **non dentro un'anteprima/iframe**.
* **Funzioni del browser usate:** sensori di movimento e orientamento (`devicemotion`, `deviceorientation`), Web Bluetooth, Web Serial, Screen Wake Lock, Web Audio, Vibration, Fullscreen e blocco dell'orientamento, `localStorage`,
  service worker e Cache Storage, manifest, animazioni (CSS e `Element.animate`, per il neon) e `prefers-reduced-motion`. **Ognuna è facoltativa**: se manca, l'app lo dice e continua con il resto (l'unica indispensabile per misurare è l'accesso ai sensori, dal telefono o da un sensore esterno, oppure la simulazione).
* **Permessi:** sensori di movimento per il sito (di norma concessi da Chrome); «dispositivi vicini» per il Bluetooth; la porta USB si concede dal selettore del browser. Nient'altro (nessuna posizione, nessuna fotocamera, nessun microfono).
* **Hardware facoltativo:** un sensore IMU Bluetooth (WitMotion WT901BLE / BWT901 / WT9011DCL — **da verificare**), un sensore USB-seriale con cavo **OTG**, oppure un sensore «fai da te» che invia righe di testo.
* **Non supportati:** iPhone/Safari (non ha Web Bluetooth né Web Serial; il resto non è stato provato).

---

## 4. Per sviluppare e verificare (non servono per usare l'app)

| Strumento | Per che cosa | Versione usata nella verifica |
|---|---|---|
| **Node.js ≥ 18** (nessun pacchetto npm) | build, test dei calcoli, controllo a mutazioni, verifica delle impronte, studio statistico | 22.23.5 |
| **Python 3** + `playwright` (`pip install playwright`) | test nel browser | Python 3.13, Playwright 1.63.0 |
| **Chrome o Chromium** | test nel browser (`CHROME_PATH=/percorso` per sceglierlo; altrimenti il Chromium di Playwright) | Chromium 157 |
| Python 3 + `numpy`, `Pillow`, `scipy` | solo `tools/make_icons.py` (rigenera le icone) | numpy 2.5.3, Pillow 12.3.0, scipy 1.18.1 |

Un server locale per provare l'app (`python3 -m http.server`, dentro `release/`) basta; non serve nient'altro.

---

## 5. Elenco di tutti i file della cartella

**Radice**

| File | Contenuto |
|---|---|
| `CiuchinoLevel_V1.2.html` | **file ufficiale V1.2**: l'app in un solo file (= `release/index.html`) |
| `README.md` | installare, usare, sviluppare |
| `PROJECT_STATE.md` | stato del progetto: architettura, modello matematico, sensori, decisioni, problemi noti |
| `CHANGELOG.md` | registro delle versioni |
| `FILES.md` | questo elenco |
| `SHA256SUMS.txt` | impronte SHA-256 dei file congelati (controllo: `node tools/verify-release.mjs`) |
| `package.json` | comandi `npm run …`; nessuna dipendenza |
| `.gitignore` | esclude `build/`, `node_modules/`, `__pycache__/`, `tests/ui/_out/` |

**`archivio/`** — `CiuchinoLevel_V1.0.html` (337.656 byte) e `CiuchinoLevel_V1.1.html` (338.119 byte): i file ufficiali delle versioni precedenti, intatti, solo per confronto o ritorno a una versione precedente. Non servono per eseguire o costruire la V1.2; le loro impronte sono in `SHA256SUMS.txt`.

**`release/`** — pacchetto PWA **congelato** (7 file, §1.2).

**`src/`** — sorgenti da cui `tools/build.mjs` ricostruisce `release/` identico, byte per byte

| File | Contenuto |
|---|---|
| `src/template.html` | **il codice dell'app** (HTML, CSS, JavaScript) con tre segnaposto: `/*__FONTS__*/`, `<!--__ICON__-->`, `__BRAY_B64__` |
| `src/pwa/sw.js`, `src/pwa/manifest.webmanifest` | service worker e manifest (copiati in `release/` così come sono) |
| `src/assets/icons/*.png` | le quattro icone (192, 512, maskable 192 e 512) |
| `src/assets/favicon-64.png` | favicon, incorporata nel file HTML |
| `src/assets/raglio_originale.mp3` | il raglio (65.246 byte), incorporato nel file HTML |
| `src/assets/originali/ciuchino-level-originale.png` | l'immagine originale dell'icona (1254×1254, 2,4 MB), da cui `tools/make_icons.py` ricava le icone |
| `src/fonts/*.woff2` | Barlow 400 e 600, Barlow Condensed 700 (latino) |
| `src/fonts/LICENSE-Barlow.txt`, `LICENSE-BarlowCondensed.txt` | licenza SIL Open Font License 1.1 dei caratteri |

**`tools/`**

| File | Contenuto |
|---|---|
| `build.mjs` | costruisce l'app (`build/`) e con `--check` la confronta con `release/` |
| `verify-release.mjs` | controlla `SHA256SUMS.txt` e che il file ufficiale sia uguale a `release/index.html` |
| `study-advice.mjs` | statistiche sui consigli dei cunei su terreni simulati |
| `make_icons.py` | rigenera le icone dall'immagine originale (facoltativo) |

**`tests/`** — leggono `release/index.html`

| File | Contenuto |
|---|---|
| `run-all.mjs` | lancia i 6 file Node e stampa il riepilogo (`-v` per ogni controllo) |
| `test-core.mjs` (133), `test-ext.mjs` (43), `test-bray.mjs` (27), `test-pwa.mjs` (44), `test-neon.mjs` (24), `test-i18n.mjs` (18) | test dei calcoli (289 controlli); gli ultimi due sono della V1.2 (neon e traduzioni) |
| `mutation-check.mjs` | controllo a mutazioni (21: 13 della V1.0 + 8 della V1.2) |
| `ui/run-ui.py` | lancia i test nel browser e stampa il riepilogo |
| `ui/_paths.py`, `ui/uihelp.py` | percorsi e funzioni di aiuto comuni |
| `ui/ui_test2.py` (60), `ui_test_land.py` (469), `ui_test_ext.py` (84), `ui_test_bray.py` (63), `ui_test_install.py` (119), `ui_test_v7.py` (132), `pwa_test.py` (20), `pwa_subpath_test.py` (27), `ui_test_neon.py` (46), `ui_test_golandscape.py` (41), `ui_test_lang.py` (183) | test nel browser (1.244 controlli in tutto); gli ultimi tre sono della V1.2 (neon, icona per l'orizzontale, lingua) |
| `ui/_out/` | creata dai test: schermate di prova; **non** fa parte del progetto |

**`docs/screenshots/`** — nove schermate di simulazione. Della V1.2: `06-neon-rosso`, `07-neon-arancione`, `08-inglese`, `09-icona-orizzontale`. Della V1.0, non rifatte: `01-in-piano`, `02-due-ruote`, `03-un-cuneo`, `04-orizzontale`, `05-impostazioni-cunei` (senza neon né icona; il menu dei modelli di cunei di `05…` ne elenca quattro invece di sei).

---

## 6. Risorse di terzi e diritti

| Risorsa | Origine | Diritti |
|---|---|---|
| Barlow, Barlow Condensed (latino, woff2) | pacchetto `@fontsource` 5.3.0; caratteri di «The Barlow Project Authors» (github.com/jpt/barlow) | SIL Open Font License 1.1 (testi in `src/fonts/`): uso e redistribuzione consentiti, con la licenza |
| Raglio (`raglio_originale.mp3`) | fornito dall'utente (generato con ElevenLabs, come da sua indicazione) | dell'utente |
| Immagine «Ciuchino Level» e icone derivate | fornita dall'utente | dell'utente |
| Codice dell'app, test, strumenti, documenti | scritti per questo progetto | nessuna licenza scelta (`UNLICENSED`): decide l'autore |

Nessun'altra risorsa di terzi è inclusa o richiesta.

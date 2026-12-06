# Elenco dei file e delle risorse necessarie (FILES.md)

Tutto ciò che serve per **eseguire** l'app, per **ricostruirla** e per **verificarla**. Le impronte (SHA-256) di ogni file congelato sono in `SHA256SUMS.txt`.
**File ufficiale della versione 1.4: `DonkeyLevel_V1.4.html`.** (I file ufficiali della V1.0, V1.1, V1.2, V1.3, V1.3.1, V1.3.2 e V1.3.3 — l'ultima versione stabile — sono conservati intatti in `archivio/`.)
Il prodotto e il progetto si chiamano **Donkey Level** (dentro l'app, in italiano, «Ciuchino Level»); fino alla V1.3.3 l'app sul telefono si chiamava «Camper in Piano» e i file avevano `CiuchinoLevel_…` o `CiuchinoCamperLevel_…` nel nome: la tabella dei nomi vecchi e nuovi è in `STORICO_VERSIONI.md` (§3).

---

## 1. Per eseguire l'app

### 1.1 Un file solo: `DonkeyLevel_V1.4.html` (560.763 byte)
È l'app completa e autosufficiente: pagina, stile, programma, i tre caratteri, la piccola icona della linguetta, il raglio e l'immagine dell'asino per iPhone e iPad sono **dentro il file**.
Servito da un indirizzo **https** funziona e dà accesso ai sensori. Da solo **non** si può installare come app né usare senza rete (mancano manifest, icone e service worker: i collegamenti a quei file danno solo errore 404, senza danni).
Aperto come file dal telefono (`file://`) si apre, ma **Chrome non dà i sensori**.

### 1.2 Pacchetto completo: i 7 file di `release/`, **tutti nella stessa cartella**

| File | Byte | A che cosa serve | Se manca |
|---|---|---|---|
| `index.html` | 560.763 | l'app (identica al file ufficiale) | l'app non c'è |
| `sw.js` | 1.583 | service worker: tiene l'app in memoria (uso senza rete) e la aggiorna; il nome della sua cache cambia a ogni versione (`donkey-level-v1.4`) | niente uso senza rete; il pannello «Installa come app» lo segnala |
| `manifest.webmanifest` | 707 | nome («Donkey Level»: non si traduce), colori, a schermo intero, elenco icone | Chrome non propone l'installazione |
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
* **Incorporato nel file:** caratteri *Barlow* 400 e 600 e *Barlow Condensed* 700 (solo latino, woff2 in base64), favicon 64 px, raglio (mp3 in base64), immagine dell'asino per iPhone e iPad (WebP in base64).
* **Dati dell'utente:** restano nel telefono, in `localStorage` (chiave `camper-in-piano.v1`: è un nome interno e **non** cambia con il nome dell'app). Copia di sicurezza: testo da copiare/incollare nell'app.

---

## 3. Requisiti dell'ambiente di esecuzione

* **Browser:** Chrome su Android, aggiornato (il codice descrive il comportamento di Chrome 121 o più recente per i permessi dei sensori). La pagina deve essere in **contesto sicuro** (https oppure `http://localhost`) e **non dentro un'anteprima/iframe**.
* **Funzioni del browser usate:** sensori di movimento e orientamento (`devicemotion`, `deviceorientation`), Web Bluetooth, Web Serial, Screen Wake Lock, Web Audio, Vibration, Fullscreen e blocco dell'orientamento, `localStorage`,
  service worker e Cache Storage, manifest, animazioni (CSS e `Element.animate`, per il neon) e `prefers-reduced-motion`. **Ognuna è facoltativa**: se manca, l'app lo dice e continua con il resto (l'unica indispensabile per misurare è l'accesso ai sensori, dal telefono o da un sensore esterno, oppure la simulazione).
* **Permessi:** sensori di movimento per il sito (di norma concessi da Chrome); «dispositivi vicini» per il Bluetooth; la porta USB si concede dal selettore del browser. Nient'altro (nessuna posizione, nessuna fotocamera, nessun microfono).
* **Hardware facoltativo:** un sensore IMU Bluetooth (WitMotion WT901BLE / BWT901 / WT9011DCL — **da verificare**), un sensore USB-seriale con cavo **OTG**, oppure un sensore «fai da te» che invia righe di testo.
* **Non supportati:** iPhone e iPad. Safari non ha Web Bluetooth né Web Serial; dalla V1.3.3 all'avvio compare anche il popup dell'asino e l'app non si usa (il resto non è stato provato su un iPhone vero).

---

## 4. Per sviluppare e verificare (non servono per usare l'app)

| Strumento | Per che cosa | Versione usata nella verifica |
|---|---|---|
| **Node.js ≥ 18** (nessun pacchetto npm) | build, test dei calcoli, controllo a mutazioni, verifica delle impronte, studio statistico | 22.23.5 |
| **Python 3** + `playwright` (`pip install playwright`) | test nel browser | Python 3.13, Playwright 1.63.0 |
| **Chrome o Chromium** | test nel browser (`CHROME_PATH=/percorso` per sceglierlo; altrimenti il Chromium di Playwright) | Chromium 157 |
| Python 3 + `numpy`, `Pillow`, `scipy` | solo `tools/make_icons.py` (rigenera le icone) | numpy 2.5.3, Pillow 12.3.0, scipy 1.18.1 |
| Python 3 + `Pillow` (con il WebP) | solo `tools/make_donkey.py` (rigenera l'immagine dell'asino) | Pillow 12.3.0 |

Un server locale per provare l'app (`python3 -m http.server`, dentro `release/`) basta; non serve nient'altro.

---

## 5. Elenco di tutti i file della cartella

**Radice**

| File | Contenuto |
|---|---|
| `DonkeyLevel_V1.4.html` | **file ufficiale V1.4**: l'app in un solo file (= `release/index.html`) |
| `RIPARTIRE_QUI.md` | **da aprire per primo in una nuova chat**: ordine di lettura, comandi di controllo con l'esito atteso, che cosa non toccare, patti di lavoro con l'utente, idee aperte, testo pronto da incollare |
| `README.md` | installare, usare, sviluppare |
| `STORICO_VERSIONI.md` | tutte le versioni dalla V1.0 alla V1.4: date, file ufficiali (nome di allora e di oggi), dimensioni, impronte, novità, prove; la tabella dei nomi vecchi e nuovi |
| `PROJECT_STATE.md` | stato del progetto: architettura, modello matematico, sensori, decisioni, problemi noti |
| `CHANGELOG.md` | registro delle versioni (in alto la voce «1.4») |
| `FILES.md` | questo elenco |
| `SHA256SUMS.txt` | impronte SHA-256 dei file congelati (controllo: `node tools/verify-release.mjs`) |
| `package.json` | comandi `npm run …`; nessuna dipendenza |
| `.gitignore` | esclude `build/`, `node_modules/`, `__pycache__/`, `tests/ui/_out/` |

**`archivio/`** — `DonkeyLevel_V1.0.html` (337.656 byte), `DonkeyLevel_V1.1.html` (338.119 byte), `DonkeyLevel_V1.2.html` (390.619 byte), `DonkeyLevel_V1.3.html` (399.937 byte), `DonkeyLevel_V1.3.1.html` (401.151 byte), `DonkeyLevel_V1.3.2.html` (402.771 byte) e `DonkeyLevel_V1.3.3.html` (560.461 byte, l'**ultima versione stabile**): i file ufficiali delle versioni precedenti, intatti (hanno solo cambiato nome, due volte: prima `CiuchinoLevel_V….html`, poi `CiuchinoCamperLevel_V….html`; stessi byte, stesse impronte), solo per confronto o ritorno a una versione precedente. Non servono per eseguire o costruire la V1.4 (la V1.3.3 serve soltanto a `tools/verify-rename.mjs` e a `tests/ui/layout_rename_check.py`); le loro impronte sono in `SHA256SUMS.txt`.

**`release/`** — pacchetto PWA **congelato** (7 file, §1.2).

**`src/`** — sorgenti da cui `tools/build.mjs` ricostruisce `release/` identico, byte per byte

| File | Contenuto |
|---|---|
| `src/template.html` | **il codice dell'app** (HTML, CSS, JavaScript) con quattro segnaposto: `/*__FONTS__*/`, `<!--__ICON__-->`, `__BRAY_B64__`, `__DONKEY_B64__` |
| `src/pwa/sw.js`, `src/pwa/manifest.webmanifest` | service worker e manifest (copiati in `release/` così come sono) |
| `src/assets/icons/*.png` | le quattro icone (192, 512, maskable 192 e 512) |
| `src/assets/favicon-64.png` | favicon, incorporata nel file HTML |
| `src/assets/raglio_originale.mp3` | il raglio (65.246 byte), incorporato nel file HTML |
| `src/assets/ciuchino-android.webp` | **(V1.3.3)** l'immagine dell'asino con gli occhiali da sole del popup per iPhone e iPad (WebP con trasparenza, 720×733, 114.820 byte), incorporata nel file HTML; la ricava `tools/make_donkey.py` |
| `src/assets/originali/donkey-level-originale.png` | l'immagine originale dell'icona (1254×1254, 2,4 MB; prima `ciuchino-level-originale.png` e poi `ciuchino-camper-level-originale.png`: stessi byte, stessa impronta), da cui `tools/make_icons.py` ricava le icone: le cinque immagini rigenerate coincidono con quelle congelate |
| `src/assets/originali/ciuchino-sceglie-android-originale.png` | **(V1.3.3)** l'immagine originale dell'asino con gli occhiali da sole (1243×1265, 2,5 MB), fornita dall'utente, da cui `tools/make_donkey.py` ricava la copia ridotta |
| `src/fonts/*.woff2` | Barlow 400 e 600, Barlow Condensed 700 (latino) |
| `src/fonts/LICENSE-Barlow.txt`, `LICENSE-BarlowCondensed.txt` | licenza SIL Open Font License 1.1 dei caratteri |

**`tools/`**

| File | Contenuto |
|---|---|
| `build.mjs` | costruisce l'app (`build/`) e con `--check` la confronta con `release/` |
| `verify-release.mjs` | controlla `SHA256SUMS.txt` e che il file ufficiale sia uguale a `release/index.html` |
| `verify-rename.mjs` | **(V1.4)** prova che la V1.4 differisce dalla V1.3.3 solo per le 12 sostituzioni di nome scritte dentro lo strumento (`node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3`; senza argomento controlla solo `index.html`, con la V1.3.3 di `archivio/`) |
| `study-advice.mjs` | statistiche sui consigli dei cunei su terreni simulati (dalla V1.3 anche con la tolleranza predefinita 0,7°) |
| `make_icons.py` | rigenera le icone dall'immagine originale (facoltativo) |
| `make_donkey.py` | **(V1.3.3)** rigenera `src/assets/ciuchino-android.webp` dall'originale dell'asino (facoltativo) |

**`tests/`** — leggono `release/index.html`

| File | Contenuto |
|---|---|
| `run-all.mjs` | lancia gli 8 file Node e stampa il riepilogo (`-v` per ogni controllo) |
| `test-core.mjs` (133), `test-ext.mjs` (43), `test-bray.mjs` (27), `test-pwa.mjs` (44), `test-neon.mjs` (24), `test-i18n.mjs` (18), `test-settings.mjs` (16), `test-platform.mjs` (28) | test dei calcoli (333 controlli); gli ultimi quattro sono neon e traduzioni (V1.2), impostazioni (V1.3: tolleranza 0,7°, passaggio dei dati, lato di rotazione) e riconoscimento di iPhone e iPad (V1.3.3) |
| `mutation-check.mjs` | controllo a mutazioni (38: 13 della V1.0 + 8 della V1.2 + 5 della V1.3 + **12 della V1.3.3** sul riconoscimento di iPhone e iPad e sul popup; lancia anche `test-platform.mjs`) |
| `ui/run-ui.py` | lancia i test nel browser e stampa il riepilogo |
| `ui/_paths.py`, `ui/uihelp.py` | percorsi e funzioni di aiuto comuni |
| `ui/ui_test2.py` (60), `ui_test_land.py` (469), `ui_test_ext.py` (84), `ui_test_bray.py` (63), `ui_test_install.py` (119), `ui_test_v7.py` (132), `pwa_test.py` (20), `pwa_subpath_test.py` (27), `ui_test_neon.py` (46), `ui_test_golandscape.py` (44), `ui_test_lang.py` (186), `ui_test_v13.py` (112), `ui_test_share.py` (100), `ui_test_support.py` (146), `ui_test_ios.py` (31; due controlli rafforzati alla chiusura stabile) | test nel browser (1.639 controlli in tutto: **sulla V1.4 ne sono stati rieseguiti 1.290**, in 10 file su 15, vedi `docs/verifiche/2026-12-06_V1.4.md`; sulla V1.3.3 stabile erano stati eseguiti tutti, 1.636); gli ultimi sette sono neon, icona per l'orizzontale e lingua (V1.2), le due domande (V1.3), il pulsante «Condividi» (V1.3.1), le due scelte «Dona con PayPal» / «Dillo ad un amico!» (V1.3.2) e il popup dell'asino (V1.3.3) |
| `ui/mutate-ios.py` | **(chiusura stabile)** rotture di prova del popup dell'asino nel browser: in una copia temporanea si rompe l'app in un punto (20 rotture) e `ui_test_ios.py` deve fallire per il motivo giusto; non fa parte di `run-ui.py` (circa 7 minuti) |
| `ui/upgrade_from_1_3_3.py` (24) | **(V1.4)** aggiornamento dalla V1.3.3 alla V1.4 con piani e impostazioni già salvati, su un sito locale; vuole la cartella `release/` della V1.3.3 (`python3 tests/ui/upgrade_from_1_3_3.py CARTELLA`); non fa parte di `run-ui.py` |
| `ui/layout_rename_check.py` (58) | **(V1.4)** intestazione e pulsante «Ti piace…?» con il nome nuovo, in italiano e in inglese, a cinque larghezze e in orizzontale: mai più alti della V1.3.3; non fa parte di `run-ui.py` |
| `ui/_out/` | creata dai test: schermate di prova; **non** fa parte del progetto |

**`docs/screenshots/`** — quattordici schermate di simulazione. Della V1.3.3: `14-popup-asino-iphone` (un Chromium che si finge iPhone). Della V1.3.2: `13-scelte-dona-e-condividi`. Della V1.3.1: `12-pulsante-condividi` (il pulsante com'era, con il vecchio testo). Della V1.3: `10-domanda-lato-rotazione`, `11-domanda-tolleranza`. Della V1.2: `06-neon-rosso`, `07-neon-arancione`, `08-inglese`, `09-icona-orizzontale`. Della V1.0, non rifatte: `01-in-piano`, `02-due-ruote`, `03-un-cuneo`, `04-orizzontale`, `05-impostazioni-cunei` (senza neon né icona; il menu dei modelli di cunei di `05…` ne elenca quattro invece di sei). Sono tutte della V1.3.3 o precedenti: in alto mostrano ancora «Camper in Piano» e non sono state rifatte per la V1.4.

**`docs/verifiche/`** — `2026-12-06_V1.4.md`: gli esiti delle prove della V1.4 (che cosa è stato rifatto e che cosa **no**; comandi, ambiente, risultati, orari); `2026-12-05_V1.3.3-stabile.md`: gli esiti delle prove fatte per chiudere la V1.3.3 come stabile (comandi, ambiente, risultati, orari, l'unico controllo fallito alla prima serie e com'è andata). Sono testo: non servono per eseguire o costruire l'app.

---

## 6. Risorse di terzi e diritti

| Risorsa | Origine | Diritti |
|---|---|---|
| Barlow, Barlow Condensed (latino, woff2) | pacchetto `@fontsource` 5.3.0; caratteri di «The Barlow Project Authors» (github.com/jpt/barlow) | SIL Open Font License 1.1 (testi in `src/fonts/`): uso e redistribuzione consentiti, con la licenza |
| Raglio (`raglio_originale.mp3`) | fornito dall'utente (generato con ElevenLabs, come da sua indicazione) | dell'utente |
| Immagine dell'icona (fornita dall'utente con il nome «Ciuchino Level») e icone derivate | fornita dall'utente | dell'utente |
| Immagine dell'asino con gli occhiali da sole (popup per iPhone e iPad) | fornita dall'utente (file «Ciuchino_sceglie_Android.png») | come le altre immagini del progetto |
| Codice dell'app, test, strumenti, documenti | scritti per questo progetto | nessuna licenza scelta (`UNLICENSED`): decide l'autore |

Nessun'altra risorsa di terzi è inclusa o richiesta.

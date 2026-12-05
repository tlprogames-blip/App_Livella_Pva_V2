# Ciuchino Level — V1.2

Livella per camper che dice **su quali ruote mettere i cunei e a che altezza**. È un'app web installabile (PWA) per Chrome su Android: usa i sensori del
telefono oppure un sensore IMU esterno (Bluetooth o USB). Funziona **senza server, senza account e senza rete** (la rete serve solo per aprirla la prima volta).
Dentro l'app si chiama «Camper in Piano»; «Ciuchino Level» è il nome del progetto e dell'icona (un asinello con una livella).

---

## ★ La versione ufficiale V1.2

> ### `CiuchinoLevel_V1.2.html`
> App completa in **un solo file** (390.619 byte) · SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`

* È identica, byte per byte, a `release/index.html`. È la V1.1 con **tre novità**: il **neon** (luce rossa lenta dietro il camper quando con i cunei scelti non è possibile metterlo in piano: l'app dice allora **«Non è possibile mettere in piano»** e non indica né ruote né centimetri;
  luce arancione molto lenta quando si può migliorare: l'app indica quante ruote alzare e di quanto; spenta in piano), un'**icona** in alto a destra del disegno che porta direttamente alla vista orizzontale a schermo intero,
  e la **scelta della lingua** in Impostazioni (italiano, che resta la lingua di partenza, oppure inglese). Il calcolo dei consigli, i sensori e il resto sono quelli della V1.1; il piè di pagina dell'app ora dice «versione 1.2».
* La **V1.1** e la **V1.0** sono conservate intatte in `archivio/` (V1.1: 338.119 byte, SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`; V1.0: 337.656 byte, SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`).
* Per **installarla come app** e usarla senza rete servono anche gli altri 6 file di `release/` (service worker, manifest, 4 icone): vedi sotto. **Per aggiornare una app già pubblicata non basta sostituire l'HTML**: vedi «Aggiornare una versione già pubblicata».
* Per controllare che nulla sia stato modificato: `node tools/verify-release.mjs`.

> **Stato onesto della V1.2.** Tutte le prove sono simulazioni su un computer (sensori finti, Bluetooth e USB finti). Le prime versioni sono state usate dall'utente sul suo Pixel 9 Pro XL;
> le ultime modifiche (modelli di cunei, 2 o 3 cunei, un cuneo solo, e ora **neon, icona e inglese**) **non sono ancora state provate sul telefono né sul camper**, e il parser del sensore WitMotion non è mai stato provato con un sensore vero.
> **Le soglie del neon sono interpretazioni** della richiesta, fatte dall'assistente che ha scritto la V1.2: rosso quando serve più del gradino più alto dei cunei scelti **+ 15 cm**, 2 cm di isteresi, neon attivo anche da fermo. **L'inglese non è stato riletto da una persona di madrelingua.** Entrambe le cose vanno confermate con l'uso.
> Le altezze dei due modelli aggiunti nella V1.1 sono lette da un disegno quotato, non misurate sui cunei. **Con il Fiamma Level Up Premium alla tolleranza predefinita (0,6°) circa 1 terreno simulato su 70
> non arriva mai in piano (i cunei «rimbalzano» fra davanti e dietro): portare la tolleranza a 0,7° in Impostazioni lo evita.** L'elenco completo dei limiti è in [`PROJECT_STATE.md`](PROJECT_STATE.md), §10.

---

## Cosa c'è in questa cartella

```
CiuchinoLevel-V1.2/
├── CiuchinoLevel_V1.2.html   ← FILE UFFICIALE V1.2 (l'app in un solo file)
├── README.md                 ← questo file: installare, usare, sviluppare
├── PROJECT_STATE.md          ← stato del progetto: architettura, modello matematico, decisioni, problemi noti
├── CHANGELOG.md              ← registro delle versioni (V1.2, V1.1, V1.0 e storia precedente)
├── FILES.md                  ← elenco di tutti i file e di tutte le risorse necessarie
├── SHA256SUMS.txt            ← impronte SHA-256 dei file congelati
├── package.json              ← comandi di comodo (npm run …); non ha dipendenze
├── archivio/                 ← la V1.0 e la V1.1 ufficiali (un solo file ciascuna), intatte, per confronto
├── release/                  ← pacchetto PWA da pubblicare, 7 file — CONGELATO, non si modifica
├── src/                      ← sorgenti da cui si ricostruisce release/ (template, service worker, manifest, icone, caratteri, raglio)
├── tools/                    ← build, verifica, studio statistico, generatore di icone
├── tests/                    ← test dei calcoli (Node) e test nel browser (Python + Playwright)
└── docs/screenshots/         ← 9 schermate (simulazione su computer)
```

![Neon rosso: non è possibile mettere in piano](docs/screenshots/06-neon-rosso.png)
![Neon arancione: si può migliorare](docs/screenshots/07-neon-arancione.png)
![In inglese](docs/screenshots/08-inglese.png)
![Icona per lo schermo intero in orizzontale](docs/screenshots/09-icona-orizzontale.png)

*(Schermate di simulazione su un computer, fatte con la V1.2: `06…` e `07…` il neon, `08…` l'app in inglese, `09…` l'icona in alto a destra del disegno. In `docs/screenshots/` ci sono anche `01…`–`05…`, fatte con la V1.0 e non rifatte:
le ruote da alzare, la vista orizzontale e le impostazioni dei cunei, senza neon né icona.)*

---

## Installare e usare

**Serve:** Chrome su Android e un indirizzo **https**. Chrome non dà i sensori di movimento alle pagine aperte da file o da indirizzi senza https.

1. **Pubblica** i **7 file di `release/`** (già estratti, tutti nella *stessa cartella*) su un sito https: il tuo hosting oppure GitHub Pages.
   I file sono: `index.html`, `sw.js`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `icon-maskable-192.png`, `icon-maskable-512.png`.
   Questo progetto non contiene alcuna configurazione di hosting e non ha pubblicato nulla: è una scelta di chi lo possiede. Funziona anche in una sottocartella (percorsi relativi).
2. **Apri** l'indirizzo con Chrome sul telefono → menu ⋮ → **Installa app**. Se si apre come una normale pagina internet invece che a schermo intero, apri Impostazioni › *Installa come app*: il pannello dice quale file manca o che cosa non va.
3. **Impostazioni:** lingua (italiano o inglese), passo e carreggiata del camper (cm), modello dei cunei (o gradino e altezza massima a mano), quanti cunei hai (2 o 3), tolleranza, e come è rivolta la parte alta del telefono.
4. **Piani › Memorizza piano:** con il camper già **in piano** (controllato con una livella a bolla) e il telefono appoggiato nel posto che userai di solito. Servono 5 secondi.
5. **Livella:** l'app mostra beccheggio e rollio e dice quali ruote alzare («Solleva 2 ruote», «Basta un cuneo»…), con una luce **arancione** lenta dietro il camper. Sali sui cunei, l'app rilegge, e quando è verde sei in piano (la luce si spegne).
   Se i cunei che hai scelto non bastano, la luce è **rossa** e l'app dice «**Non è possibile mettere in piano**»: cerca un punto meno inclinato.

Facoltativi, in Impostazioni: bip e vibrazione, **raglio dopo 4 secondi di bolla verde**, vista **orizzontale a schermo fisso** (per un monitor in cast: da Impostazioni, oppure con l'**icona** in alto a destra del disegno quando il telefono è in verticale), schermo sempre acceso, sensore esterno.
Senza sensori si può provare tutto con «Simulazione».

Sensore esterno (Bluetooth o USB): vedi [`PROJECT_STATE.md`](PROJECT_STATE.md) §6–7. Via USB serve un cavo OTG.

### Aggiornare una versione già pubblicata

Non basta sostituire il solo `index.html`: il telefono usa il **service worker** (`sw.js`), che cambia a ogni versione (il nome della sua cache dice `v1.2`). Carica **tutti e 7 i file di `release/`** sopra quelli vecchi, con gli stessi nomi.
Apri l'app: la prima volta scarica la versione nuova, **alla seconda apertura** la vedi (il piè di pagina dice «versione 1.2»). Piani e impostazioni salvati restano sul telefono.

---

## Provare l'app dal computer

```
cd release
python3 -m http.server 8000        # poi apri http://localhost:8000 con Chrome
```

`localhost` conta come indirizzo sicuro, quindi il service worker funziona; un computer non ha i sensori di movimento: usa **Impostazioni › Simulazione**.
(Dal telefono, `http://indirizzo-del-computer:8000` **non** basta: senza https i sensori restano bloccati.)

---

## Sviluppare

**Requisiti.** Per costruire e per i test dei calcoli: **Node.js 18 o più recente** (nessun pacchetto da installare). Per i test nel browser: Python 3, `pip install playwright` e Chrome o Chromium
(se serve, `CHROME_PATH=/percorso/di/chrome`). Per rigenerare le icone (facoltativo): Python 3 con numpy, Pillow e scipy.

**Comandi** (dalla cartella principale; equivalenti `npm run …` se hai npm):

| Comando | Che cosa fa |
|---|---|
| `node tests/run-all.mjs` | **289 controlli** sui calcoli: assi, piano memorizzato, angoli, ruote e cunei, arrotondamento, modelli, parser dei sensori, raglio, installazione, neon, traduzioni (pochi secondi) |
| `node tests/mutation-check.mjs` | rompe di proposito 21 punti del codice in una copia e verifica che i test se ne accorgano |
| `python3 tests/ui/run-ui.py` | **1.244 controlli nel browser** con sensori finti (circa 14 minuti); salva le schermate in `tests/ui/_out/` |
| `node tools/build.mjs` | costruisce l'app dai sorgenti di `src/` in `build/` |
| `node tools/build.mjs --check` | ricostruisce in memoria e confronta, byte per byte, con `release/` |
| `node tools/verify-release.mjs` | controlla le impronte di `SHA256SUMS.txt` e che il file ufficiale sia uguale a `release/index.html` |
| `node tools/study-advice.mjs` | statistiche sui consigli dei cunei su terreni casuali simulati |

**Come è fatta.** Un solo file HTML: `src/template.html` (CSS, HTML e un solo `<script>`), con tre segnaposto (caratteri, favicon, raglio) che la build incorpora in base64.
La logica di calcolo sta in blocchi delimitati da marcatori (`CORE`, `PARSERS`, `BRAY`, `PWA`, e dalla V1.2 `I18N`, il dizionario inglese) che i test estraggono e provano senza browser. Dettagli in [`PROJECT_STATE.md`](PROJECT_STATE.md) §2.

**Per cambiare qualcosa** (la V1.2 non si tocca: ogni modifica fa una nuova versione; per aggiungere un modello di cunei basta una riga in `WEDGE_PRESETS`, per un testo nuovo `t('testo italiano')` più una voce in `EN`, per cambiare le soglie del neon due costanti: vedi `PROJECT_STATE.md` §4 e §13):
1. modifica `src/template.html` (o gli altri file di `src/`), una modifica piccola per volta;
2. `node tools/build.mjs` e prova l'app da `build/` servita in https o da `localhost`;
3. lancia i test (tabella sopra) e, se hai cambiato le costanti del calcolo, `node tools/study-advice.mjs`;
4. per pubblicare: aggiorna il numero di versione nel piè di pagina, il nome della cache in `src/pwa/sw.js` (senza, i telefoni restano sulla versione vecchia), `package.json`, `CHANGELOG.md` e `SHA256SUMS.txt`.

I test leggono `release/index.html`: per provare una versione nuova copia lì la build, oppure cambia il percorso nei test.

---

## Documenti

* [`PROJECT_STATE.md`](PROJECT_STATE.md) — **da leggere per primo** se si riprende il progetto: obiettivo, architettura, modello matematico, quattro appoggi e cunei, calibrazione, sensori, BLE/USB,
  stabilizzazione, funzioni implementate, **problemi noti**, **decisioni da non cambiare**, test.
* [`CHANGELOG.md`](CHANGELOG.md) — le versioni 1.2, 1.1 e 1.0 e la storia che le ha precedute.
* [`FILES.md`](FILES.md) — ogni file del progetto e ogni risorsa necessaria per eseguirlo.

## Diritti e licenze

* **Caratteri** Barlow e Barlow Condensed: SIL Open Font License 1.1 (testi in `src/fonts/`).
* **Raglio** (`src/assets/raglio_originale.mp3`) e **immagine dell'icona** (`src/assets/originali/ciuchino-level-originale.png`): forniti dall'utente, che ne detiene i diritti.
* **Codice dell'app e dei test:** nessuna licenza è stata scelta (`package.json`: `UNLICENSED`); decide l'autore del progetto.

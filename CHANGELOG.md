# Registro delle versioni (CHANGELOG)

Formato ispirato a «Keep a Changelog». Numeri di versione: MAGGIORE.MINORE.CORREZIONE. Date: AAAA-MM-GG. Il testo è in italiano come l'app.
La voce più recente è in alto. Ogni nuova versione deve aggiungere qui la sua voce (vedi `PROJECT_STATE.md`, §13).
**Nomi:** il prodotto e il progetto si chiamano «Donkey Level» dal 2026-12-06 (V1.4); dentro l'app, in italiano, «Ciuchino Level». Prima: «Ciuchino Camper Level» (progetto, 2026-12-05/06; mai dentro l'app) e «Ciuchino Level» (progetto fino al 2026-12-05; sul telefono l'app si chiamava «Camper in Piano»). Le voci più vecchie citano i nomi dei file **com'erano allora** (`CiuchinoLevel_V….html`, poi `CiuchinoCamperLevel_V….html`): oggi sono `DonkeyLevel_V….html` in `archivio/` (stessi byte, stesse impronte). La tabella dei nomi è in `STORICO_VERSIONI.md`, §3.

---

## [2.5] — 2026-12-12 — Versione stabile, stessa dell'APK 2.5

Riportata nella PWA la 2.5 dell'APK (repo Donkey_Level_APK, Release apk-v2.5); le prove 2.2, 2.3 e 2.4 erano solo nell'APK.
Stesso `src/template.html` dell'APK 2.5, con tre differenze: la riga della versione in Impostazioni («versione 2.5 stabile»); nel browser lo schermo intero verticale automatico si chiede solo dopo un tocco (senza, Chrome scrive un errore in console; nell'APK nessun cambiamento); cambiando lingua, l'inclinometro già disegnato si riscrive nella nuova lingua (lo stato «Nessun dato» restava in italiano). Le ultime due vanno riportate nell'APK alla prossima versione.

- **Inclinometro** (seconda pagina, si apre scorrendo di lato sulla Livella): inclinazione laterale e pendenza con Ciuchino da dietro e di fianco; pericolo oltre 20° di lato e 25° di pendenza; altitudine sul livello del mare (GPS corretto col geoide EGM96, `src/assets/geoide/`) e velocità.
- **Confort** (terza pagina): da che parte sarà il sole dalle 16:00 alle 19:00 attorno al camper, con la bussola; viste 2D e 3D (8 pose di Ciuchino), gira orizzonte o camper, avviso sole sulla porta (lato destro).
- Livella, inclinometro e Confort sono un unico foglio con i puntini delle pagine; swipe al 20% (10% in orizzontale).
- **Schermo intero in verticale** (icona telefono verticale): la Livella parte già così all'apertura e tornando dalle altre pagine; riquadro avvisi sempre aperto.
- **Grafica della livella** a scelta in Impostazioni › Uso: Classica o Ciuchino dall'alto (tubo neon sulla sagoma, gomme vere, onde al posto della spia del motore).
- **Sicurezza in viaggio** oltre 40 km/h (prima 10), si sblocca sotto 35 e torna alla pagina di prima; niente inclinometro automatico.
- In orizzontale: via l'etichetta del piano, icona «gira lo schermo» a destra del camper.
- Pagina iniziale a scelta (Livella, Inclinometro, Confort); pannello Simulazione nascosto.
- Corretto: le Impostazioni aperte dall'ingranaggio in orizzontale restavano bloccate.
- Nella PWA: il blocco della rotazione e lo schermo intero dipendono dal browser (Chrome li concede solo in certi casi); la bussola usa `deviceorientationabsolute`.
- Prove: 624 controlli Node in simulazione e prove nel browser (tests/ui) adeguate alle regole nuove (simulazione nascosta, 40 km/h, GPS sempre acceso, piano in piedi solo «fronte», impostazione «skin»); le prove nel browser tolgono lo schermo intero verticale automatico, che è provato nella repo dell'APK. Restano i 6 controlli di contrasto del tema chiaro che fallivano già dalla V1.7.1. Tiziano ha provato l'APK sul camper; sensore WitMotion e Android Auto non ancora provati.

## [2.1] — 2026-12-10 — Versione stabile, stessa dell'APK 2.1

**Richiesta (2026-12-10, 22:49):** «Si rilasciamo la versione stabile e aggiorniamo anche la pwa a questa versione. […] nominiamo tutti e due i progetti con unica versione 2.1?». Da qui la PWA (questa repo) e l'APK (repo privata `Donkey_Level_APK`, Release `apk-v2.1`) hanno lo **stesso numero di versione** e la stessa `src/template.html`. Le parti solo Android (Android Auto, plugin nativi, `apk/shim.js`) restano nella repo dell'APK: nella pagina c'è solo `carPush()`, che senza l'app Android non fa nulla.

**File ufficiale:** `DonkeyLevel_V2.1.html` — 1.614.831 byte — SHA-256 `a56bcb254ec1686333c814e5f0097444112e0651230ebd7de13fca2f6ef530d0`. Identico a `release/index.html` e a `index.html` nella radice. La V2.0 è in `archivio/DonkeyLevel_V2.0.html` (intatta). Cache del service worker: `donkey-level-v2.1`. **Dichiarata STABILE dall'utente.**

### Che cosa cambia per l'utente (tutto fatto e provato prima sull'APK, 2026-12-09/10)
1. **Piani guidati.** Niente più scheda Piani: Impostazioni › Piani › «Memorizza piano» chiede il sensore (telefono o Bluetooth), con il telefono il verso (cabina, destra, sinistra), ricorda di metterlo al suo posto, poi memorizza. Nomi automatici (Piano fronte, laterale destro, laterale sinistro, sensore); al massimo 3 col telefono e 1 col sensore, uno nuovo dello stesso tipo sostituisce il vecchio. Il piano in uso segue il verso del telefono. Accanto al camper: nome del piano e icona del verso. In orizzontale un ingranaggio porta alle Impostazioni. Sensore USB nascosto (il codice resta).
2. **Schermata Livella ferma in verticale:** riquadro del messaggio ad altezza fissa (il messaggio più lungo, italiano e inglese), il messaggio cambia solo se la nuova situazione dura 1 secondo; tolta la scritta «In movimento».
3. **Motore acceso:** soglie fisse misurate dall'utente sul camper: accensione sopra 0,300 m/s², spegnimento sotto 0,100 (erano 0,070 e 0,045).
4. **Tre colori del camper:** verde lampeggiante (verde fluo) con i gradini se i cunei portano nella tolleranza scelta; arancione «Piano sconsigliato» con i gradini e i cm che mancano se i cunei portano solo entro ±2° (si indica la tolleranza più stretta raggiungibile); rosso «Non è possibile mettere in piano», testo più piccolo e senza misure. Verde e arancione solo se nessuna ruota va «oltre il cuneo» (niente più margine di 15 cm). Con i cunei a gradini sulla ruota si vede il numero di gradini.
5. **Impostazioni:** la lingua è la prima voce.
6. **Orizzontale:** lo schermo gira dalla parte scelta (parte alta del telefono a sinistra = orizzontale primario, a destra = secondario), anche cambiando piano.

### Prove
- `node tests/run-all.mjs`: tutti i 587 controlli superati (test copiati dall'APK, con i test nuovi dei tre colori in `test-neon.mjs`).
- `node tests/mutation-check.mjs`: tutte le 185 mutazioni rilevate.
- Prove nel browser (`tests/ui/`): vedi la sezione «Prove nel browser» qui sotto (2.579 superati, 6 falliti già noti dalla V1.7.1).
- Provate dall'utente sul telefono con l'APK (stessa pagina): rotazione forzata, tre colori, gradini. **La PWA 2.1 in Chrome non è stata provata sul telefono.**

### Prove nel browser (`python3 tests/ui/run-ui.py`, Chromium del computer con sensori finti, 2026-12-11)
- 20 file, **2.579 controlli superati, 6 falliti**. I 6 sono i contrasti del tema chiaro in `ui_test_terrain` (4,41:1 invece di 4,5:1), che falliscono uguali dalla V1.7.1 con questo Chromium: non dipendono dalla 2.1. Durata circa 31 minuti.
- I test sono stati **riscritti alle regole della 2.1**, non spenti. Cosa è cambiato nelle attese, e perché:
  - niente scheda Piani: si memorizza con la procedura guidata (`wizard()` in `uihelp.py`), nomi automatici, solo «Elimina» nell'elenco; niente scelta del verso in Impostazioni (si legge il riepilogo «Telefono verso»); «Retro» salvato diventa Cabina;
  - sulle ruote il numero di gradini invece dei cm: `rows()` ricava i cm dall'altezza del gradino del modello salvato, così i controlli sui cm e il modello fisico «dopo i cunei resta in tolleranza» restano quelli di prima;
  - tre colori: dove prima c'era «oltre il cuneo» con l'avviso (3° di beccheggio, buca di 24 cm) ora c'è l'arancione «Piano sconsigliato» con l'ultimo gradino e i cm che mancano, e si controlla col modello fisico che si resti entro ±2°; `ui_test_neon` riscritto (verde, arancione, rosso, isteresi di 2 cm, discesa da 5° a 0°: rosso → arancione → verde → in piano; con ±2° l'arancione non c'è);
  - il messaggio cambia dopo 1 s di calma: le attese dopo un cambio di inclinazione sono passate a 2,2–2,6 s;
  - orizzontale: blocco dalla parte scelta (`landscape-primary` a sinistra, `landscape-secondary` a destra; con il sensore esterno `landscape`);
  - sensore USB nascosto: si controlla che la scelta non si veda (le prove USB sono tolte con la scelta);
  - il riquadro con i passi scritti (`#stp2`, «può stare anche in piedi») non c'è più: tolti i due controlli su quel testo.
- `upgrade_from_1_6.py` (prova a parte dell'aggiornamento 1.6 → 1.7, fuori da `run-ui.py`) non è stato rieseguito: serve la cartella della V1.6.

### Punto aperto (trovato con le prove, uguale nell'APK 2.1)
- «Memorizza piano» dalla vista orizzontale riporta prima in verticale, quindi il blocco «in orizzontale il piano si memorizza solo con il telefono piatto» non scatta più. Così un piano con il telefono **in piedi** si può memorizzare anche scegliendo «laterale sinistro» o «laterale destro», dove non ha senso. Da sistemare in una prossima versione (per esempio: in piedi solo con il verso Cabina). `ui_test_dash` registra com'è oggi.

---

## [2.0] — 2026-12-08 — Versione stabile: fumetto in due strisce in orizzontale e sensore WT9011DCL-BT50

**Richieste (2026-12-08):**
- 18:54: «Nella visione wide ricordati alla prossima modifica che utilizziamo il fumetto diviso in 2. Una freccia farà scorrere alla seconda immagine. Il tasto chiudi lo lasciamo visibile anche già alla prima. Invece in verticale va bene come è già.» (con le 4 strisce, italiano e inglese)
- 18:59–19:00: tolleranza alle vibrazioni +15 %; **annullata** alle 19:04 («Cancella la modifica richiesta della vibrazione»). Le soglie restano quelle della V1.10.
- 21:35: «Fai la modifica richiesta ed esegui i controlli per controllare che il sensore che ho comprato […] sia compatibile con quelli Bluetooth scelti per l'app se no aggiungilo. Battezziamo la versione 2.0 stabile.» Il sensore è il **WitMotion WT9011DCL-BT50** (Bluetooth 5.0, 0,2–200 Hz).

**File ufficiale:** `DonkeyLevel_V2.0.html` — 1.599.348 (438.199 più della V1.10) byte — SHA-256 `d21db606b5a2de819ed3bdd980a67a186df670be4947f30af707f60e62388109`. Identico a `release/index.html` e a `index.html` nella radice. La V1.10 è in `archivio/DonkeyLevel_V1.10.html` (intatta). Cache del service worker: `donkey-level-v2.0`. **Dichiarata STABILE dall'utente** (la stabile precedente era la V1.3.3). Quasi tutto l'aumento sono le quattro strisce del fumetto (WebP 900×450 incorporate).

### Che cosa cambia per l'utente
1. **Fumetto in orizzontale diviso in due strisce.** Con la vista orizzontale, il «?» apre la prima striscia (vignette 1 e 2) grande quanto lo schermo permette; una freccia rotonda a destra passa alla seconda (vignette 3 e 4), da lì una freccia a sinistra torna alla prima. «Chiudi» è visibile già sulla prima striscia. In verticale non cambia nulla (fumetto intero 2×2).
2. **Sensore WitMotion WT9011DCL-BT50:** è già compatibile (vedi sotto). Nell'elenco dei sensori il profilo si chiama ora «WitMotion WT901BLE / BWT901 / WT9011DCL», così si trova anche con il nome del modello comprato.

### Compatibilità del WT9011DCL-BT50 (controllata sui documenti WitMotion, non sul sensore vero)
- Stesso servizio Bluetooth LE del profilo `witmotion` già nell'app: servizio `0000ffe5-…`, notifiche su `ffe4`, scrittura su `ffe9`.
- Stessi pacchetti: 20 byte che iniziano con `0x55 0x61`, accelerazione nei byte 2–7 (int16 little-endian, ×16 g/32768). Il lettore li riconosce anche quando ne arrivano più in una notifica o un pacchetto è spezzato fra due notifiche (test nuovo in `tests/test-ext.mjs`).
- La ricerca usa «tutti i dispositivi», quindi il nome che il sensore annuncia non conta.
- Frequenza di serie 10 Hz: basta per la livella (media di 0,8 s). **Il rilevamento del motore acceso (filtro motori vintage) con il sensore esterno a 10 Hz non scatta**: servono misure più fitte; con il sensore del telefono funziona come prima.

### Cambia nel codice (`src/template.html`, 40 righe aggiunte e 7 tolte rispetto alla V1.10)
- `openHelp()`: in orizzontale (`isLand()`) usa `helpWide()` (immagine 900×450 + pulsante freccia `.comicnav` con `aria-label` «Vignette 3 e 4» / «Vignette 1 e 2»); `openDialog` ha l'opzione nuova `wide` (finestra fino a 860 px).
- `tools/build.mjs`: quattro segnaposto nuovi `__HELP_IT_W1_B64__`, `__HELP_IT_W2_B64__`, `__HELP_EN_W1_B64__`, `__HELP_EN_W2_B64__` (`src/assets/istruzioni/fumetto-{it,en}-wide-{1,2}.webp`, dagli originali 1408×704 in `src/assets/originali/istruzioni/fumetto-wide-*.jpg`).
- Nome del profilo WitMotion (testo italiano e voce inglese); piè di pagina «versione 2.0 stabile» / «version 2.0 stable». Quattro testi nuovi con la loro voce `EN`.

### Prove
- `node tests/run-all.mjs`: tutti i 574 controlli superati.
- Nel browser `tests/ui/ui_test_drive.py`: in orizzontale prima striscia 900×450, freccia «avanti», «Chiudi» visibile, passaggio alla seconda e ritorno, in italiano e in inglese; in verticale come prima.
- Serie completa nel browser (`python3 tests/ui/run-ui.py`, Chromium 1243): 20 file, 2594 controlli: tutti superati tranne i soliti 6 controlli di contrasto del tema chiaro in `ui_test_terrain.py` (4,41:1), che falliscono uguali dalla V1.7.1.
- `node tests/mutation-check.mjs`: tutte le 183 mutazioni rilevate.
- **Solo simulato**: la V2.0 non è stata provata sul telefono vero, e il WT9011DCL-BT50 non è mai stato collegato (arriva nei prossimi giorni). Le parti della V1.9/V1.10 provate dall'utente in auto (motore acceso, schermate di sicurezza, muto) non sono cambiate.

---

## [1.10] — 2026-12-08 — Fumetto di istruzioni e correzioni dalla prova in auto della V1.9

**Richieste (2026-12-08, dopo la prova della V1.9 sul telefono e in auto):**
- 17:09: «Il nuovo Vibrazione motore vintage ha icona troppo grande (diminuire in scale del 15 %) […] smettere dopo 2 secondi senza vibrazioni. La media delle letture può essere accorciata direi che se ora è 3 secondi la facciamo a 1. […] Il muto durante la programmazione del piano invece è ok.»
- 17:25: «Appena accendo il motore il vintage motor si accende quindi direi che va bene […] rimane che si spegne dopo troppo tempo […] Ho provato anche gli screen saver sicurezza e funzionano. Solo quello wide italiano va sostituito con questo.»
- 18:02: «Aggiungiamo […] questo fumetto di spiegazioni. Crea una icona a tema simile al mio punto interrogativo da posizionare dove ho indicato nelle frecce. Si aprono le istruzioni.» Poi «Facciamolo».

**Il numero:** dopo la 1.9 viene la **1.10** (dieci, non uno e dieci). Il file ufficiale è `DonkeyLevel_V1.10.html`, diverso da `archivio/DonkeyLevel_V1.1.html`.

**File ufficiale:** `DonkeyLevel_V1.10.html` — 1.161.149 (362.445 più della V1.9) byte — SHA-256 `7482e5346685c2620ec4f8cd1edc2a5a6d759534f3c6985fbad03f0bad24eecd`. Identico a `release/index.html` e a `index.html` nella radice. La V1.9 è in `archivio/DonkeyLevel_V1.9.html` (intatta). Cache del service worker: `donkey-level-v1.10`. **Non dichiarata stabile.** Quasi tutto l'aumento sono il fumetto in due lingue e la nuova schermata italiana (WebP incorporate).

### Che cosa cambia per l'utente
1. **Il «filtro motori vintage» si spegne prima:** circa **2 secondi** dopo la fine della vibrazione (prima circa 5,5). L'accensione è come nella V1.9 (provata in auto dall'utente: si accende appena parte il motore).
2. **La media del filtro dura 1 secondo** (prima 3): la bolla segue prima i cambiamenti veri.
3. **L'icona del motore è più piccola del 15 %.**
4. **Nuova schermata di sicurezza orizzontale in italiano** (quella inviata dall'utente, 1344×756 come l'inglese). Le altre tre non cambiano.
5. **Fumetto di istruzioni:** nella scheda Livella c'è un pulsante nuovo con una nuvoletta e il «?» (disegnato a linee come le altre icone, ispirato al disegno dell'utente). In verticale sta in basso a destra del camper, in orizzontale in basso a sinistra. Un tocco apre «Come mettere in piano il camper» con il fumetto in 4 vignette, in italiano o in inglese secondo la lingua dell'app; si chiude con «Chiudi», con Esc o toccando fuori.
6. «Memorizza piano» in silenzio: confermato dall'utente, non cambia.

### Cambia nel codice (`src/template.html`, 37 righe aggiunte e 9 tolte rispetto alla V1.9)
- Blocco `DRIVE`: `VIB_WIN` 1500 → 500 ms (la misura della vibrazione), `VIB_OFF_MS` 4000 → 1500 ms, `ENGINE_WIN` 3000 → 1000 ms; nuovo `VIB_STEADY_WIN` = 1500 ms (la finestra per dire se il telefono è fermo «in media» resta quella di prima, così l'accensione non cambia).
- `#engIco`: `scale(1.05)` → `scale(0.89)`.
- Nuovo pulsante `#helpBtn`, `openHelp()` (il fumetto in un popup `openDialog` con l'opzione nuova `comic`, che allarga la finestra), CSS `.helpbtn`, `.dlgcard.comic`, `img.comic`.
- `tools/build.mjs`: due segnaposto nuovi, `__HELP_IT_B64__` e `__HELP_EN_B64__` (`src/assets/istruzioni/fumetto-it.webp` 734×732 e `fumetto-en.webp` 800×798, fatti dagli originali dell'utente in `src/assets/originali/istruzioni/`); `src/assets/sicurezza/it-orizzontale.webp` rifatta dalla nuova immagine (originale in `src/assets/originali/sicurezza/sicurezza-IT-orizzontale-V1.10.jpg`; quella vecchia resta).
- Quattro testi nuovi, ognuno con la sua voce inglese (`EN`); quello della descrizione del fumetto per i lettori di schermo è mio.

### Interpretazioni da confermare
- Il fumetto si apre in una finestra come le altre dell'app. In orizzontale (960×432) il fumetto resta piccolo (circa 220 px di altezza) perché la finestra deve stare nello schermo con il titolo e «Chiudi».

### Prove
- `node tests/run-all.mjs`: tutti i controlli superati (`test-drive.mjs` adattato ai tempi nuovi: spento dopo 1,5 s sotto la soglia, ancora acceso dopo 1,4 s).
- Nel browser `tests/ui/ui_test_drive.py`: in più l'icona spenta 2,7 s dopo la fine della vibrazione finta, la nuova schermata italiana orizzontale, il «?» al suo posto in verticale e in orizzontale, il fumetto italiano e inglese, «Chiudi» ed Esc.
- Serie completa nel browser (`python3 tests/ui/run-ui.py`, Chromium 1243, 21 file): tutti superati tranne i soliti 6 controlli di contrasto del tema chiaro in `ui_test_terrain.py` (4,41:1), che falliscono uguali dalla V1.7.1.
- `node tests/mutation-check.mjs`: tutte le 183 mutazioni rilevate (due nuove: lo spegnimento ancora dopo 4 s e la media ancora di 3 s).
- **Solo simulato**: niente di questa versione è stato provato sul telefono vero.

---

## [1.9] — 2026-12-08 — Sicurezza in viaggio, motore acceso e silenzio mentre si memorizza il piano

**Richiesta (2026-12-08, 15:14):** «1 quando registriamo un nuovo piano disabilitiamo il suono e vibrazione perché muovono il telefono. 2 quando viene rilevata una vibrazione (motore che vibra) attiviamo il filtro motori vintage e mostriamo una icona accesa col simbolo del motore che vibra nella cabina del camper. […] Quando l'app rileva che il camper è in viaggio (oltre 10 km orari) mostra le schermate di sicurezza […] e torna alla bolla quando si rallenta.» Con le immagini (zona dell'icona, esempio dell'icona neon, quattro schermate di sicurezza) in `/mnt/project-files/prossima-versione/`.
**Decisioni dell'utente (15:16–15:20):** GPS per i 10 km/h **acceso di serie**; **senza dati di velocità non si mostra lo sfondo scuro**; «filtro motori vintage» = con il motore acceso una media più lunga delle misure, così la bolla non balla; per l'orizzontale inglese la versione nuova.

**File ufficiale:** `DonkeyLevel_V1.9.html` — 798.704 (177.165 più della V1.8) byte — SHA-256 `823f28d70e458148956dbf01d3f750aabe4664113eeb4fd85a5d134609d90716`. Identico a `release/index.html` e a `index.html` nella radice. La V1.8 è in `archivio/DonkeyLevel_V1.8.html` (intatta). Cache del service worker: `donkey-level-v1.9`. **Non dichiarata stabile.** Quasi tutto l’aumento sono le quattro schermate di sicurezza (WebP incorporate, circa 121 KB prima della codifica base64).

### Che cosa cambia per l'utente
1. **«Memorizza piano» in silenzio.** Dal tocco su «Memorizza piano» fino al risultato: niente bip, niente vibrazione «in piano», niente raglio; un raglio o una vibrazione già in corso si fermano subito. Dopo, tutto torna come prima.
2. **Motore acceso.** Quando il telefono vibra come con il motore acceso (per almeno 2 secondi, con il telefono fermo «in media»), nella cabina del camper disegnato si accende un'**icona neon del motore che vibra** (arancione come l'esempio; nel tema chiaro arancione scuro) e parte il **«filtro motori vintage»**: la bolla e i numeri usano la media degli ultimi **3 secondi** (invece di 0,8), fatta a blocchi di 0,25 s, così la vibrazione si annulla e non compare «In movimento». Con il filtro si può anche memorizzare un piano. L'icona si spegne dopo 4 secondi senza vibrazione (niente lampeggi). In Impostazioni › Diagnostica sensori c'è una riga nuova: «Vibrazione: … m/s² · motore: acceso/spento».
3. **Sicurezza in viaggio.** Con il GPS, quando il camper supera **10 km/h** (due posizioni di fila) l'app viene coperta dalla **schermata di sicurezza** («Ciuchino Level · disponibile solo quando rallenterai» / «Donkey Level · locked until you slow down»): l'immagine segue la lingua dell'app e il verso dello schermo (verticale o orizzontale). Sotto **8 km/h** torna la bolla. La schermata copre tutto, l'app sotto è ferma e muta.
   - **Acceso di serie**, con l'interruttore nuovo in Impostazioni › Uso: «Sicurezza in viaggio: oltre 10 km/h (GPS) l'app si blocca e torna alla bolla quando rallenti». Alla prima apertura il telefono chiede il permesso della posizione.
   - **Senza dati non c'è sfondo scuro:** permesso negato, GPS assente, posizioni senza velocità o nessuna posizione da 20 secondi → la livella resta usabile. Con il permesso negato Impostazioni lo dice e spiega dove consentirlo.
   - Il GPS si ascolta solo con l'app in vista e mai su iPhone/iPad (dove compare il popup dell'asino).

### Cambia nel codice (`src/template.html`, 231 righe aggiunte e 10 tolte rispetto alla V1.8)
- **Nuovo blocco puro `DRIVE`** (prima di `SETTINGS`): `vibLevel` (media quadratica delle differenze fra misure consecutive), `blockStats` (media a blocchi), `engineNext` (acceso/spento con isteresi), `fixSpeed` (velocità da `coords.speed` o, solo con posizioni precise, da due posizioni), `driveNext`/`driveLocked` (blocco oltre 10 km/h, sblocco sotto 8, nessun dato da 20 s = libero).
- `renderCore`: `engineUpdate` e `liveStats` (con il motore acceso la media lunga a blocchi), icona `#engIco` nel disegno `#rig`; raglio e avvisi tacciono con `quiet()` (misura in corso o schermata di sicurezza); `hush()` ferma raglio e vibrazione.
- `capturePlane`: `hush()` all'inizio e, con il motore acceso, la media a blocchi per la misura.
- Controllore «In viaggio» (`driveApply`, `driveStart`, `driveStop`, `driveOnFix`, `driveRender`), `#driveLock` con le due immagini; `render()` chiama `driveRender()` a ogni disegno.
- Impostazioni: voce nuova `drive` (di serie `true`; chi ha dati salvati senza questa voce la trova accesa). **La chiave del salvataggio `camper-in-piano.v1` e il campo `app` della copia di sicurezza non cambiano.**
- `tools/build.mjs`: quattro segnaposto nuovi (`__DRIVE_IT_P_B64__`, `__DRIVE_IT_L_B64__`, `__DRIVE_EN_P_B64__`, `__DRIVE_EN_L_B64__`) per le immagini di `src/assets/sicurezza/` (WebP qualità 70 fatte dagli originali dell'utente, conservati in `src/assets/originali/sicurezza/`; l'esempio dell'icona in `src/assets/originali/icona-motore-esempio.jpg`).
- Sette testi nuovi, ognuno con la sua voce inglese (`EN`).

### Interpretazioni da confermare
- **Soglie della vibrazione stimate, non misurate:** acceso sopra 0,07 m/s², spento sotto 0,045 m/s² (il rumore di un telefono fermo è circa 0,02–0,03). Vanno controllate sul camper: la riga in Diagnostica sensori mostra il valore con il motore spento e acceso.
- **Sblocco sotto 8 km/h** (non 10): così a 9–11 km/h la schermata non va e viene. Blocco alla **seconda** posizione oltre 10 km/h (circa 1–2 secondi), per non bloccare per un salto del GPS.
- Nessun pulsante per uscire dalla schermata di sicurezza (anche per il passeggero): si esce rallentando o, da fermi, spegnendo l'interruttore.

### Limiti noti
- In galleria o senza segnale per più di 20 secondi la schermata sparisce anche se si sta guidando (regola «senza dati niente sfondo scuro»).
- La vibrazione si misura solo con almeno 20 misure al secondo (il Pixel ne dà circa 60). Con il telefono tenuto in mano l'icona di solito non si accende (serve il telefono fermo «in media»), ma non è garantito.
- Il motore che vibra pochissimo (o un supporto molto morbido) può non essere riconosciuto: in quel caso tutto resta come nella V1.8.

### Prove
- `node tests/run-all.mjs`: tutti i controlli superati, con il file nuovo `tests/test-drive.mjs` (41 controlli: vibrazione con motore finto a 13 e 27 Hz, filtro a blocchi, isteresi dell'icona, velocità dal GPS, viaggio simulato con semaforo e parcheggio).
- Nel browser `tests/ui/ui_test_drive.py` (nuovo, sensori e GPS finti): schermata a 15 km/h e via a 5, le quattro immagini giuste per lingua e verso, app ferma sotto, permesso negato, interruttore spento; icona del motore con vibrazione finta, bolla non «in movimento», piano memorizzato con il motore acceso, icona spenta dopo la vibrazione; nessuna vibrazione mentre si memorizza il piano e avvisi di nuovo attivi dopo.
- Serie completa nel browser (`python3 tests/ui/run-ui.py`, Chromium 1243, 21 file): tutti i file superati tranne i 6 controlli di contrasto del tema chiaro in `ui_test_terrain.py` (icona del terreno spenta, 4,41:1), che **falliscono uguali dalla V1.7.1** con questo Chromium (1243) e non vengono da questa modifica. Tre prove vecchie sono state adattate al comportamento nuovo, non allentate: `ui_test_theme.py` (le impostazioni di serie hanno la voce `drive`), `ui_test_terrain.py` (spegne la sicurezza in viaggio nelle sue pagine, perché conta gli ascolti del GPS del terreno; dopo «Ripristina» resta acceso solo il GPS della sicurezza in viaggio), `test-i18n.mjs` e `test-settings.mjs` (la voce `drive`).
- `node tests/mutation-check.mjs`: tutte le 181 mutazioni rilevate (14 rotture nuove per il blocco `DRIVE`; le tre del tema e del GPS del terreno cercano ora un testo più lungo, perché il GPS è usato in due punti).
- Un dettaglio trovato con le prove: nella **simulazione** (Impostazioni › Diagnostica) il motore non viene mai riconosciuto. Una prova del raglio fa oscillare la bolla simulata di 3° otto volte al secondo e il filtro la scambiava per il motore; sul telefono vero un'oscillazione così del camper non è realistica, ma nella simulazione il motore semplicemente non c'è. La serie completa era girata prima di questa correzione di una riga (che vale solo in simulazione); dopo sono stati rifatti `ui_test_bray`, `ui_test_theme`, `ui_test_terrain` e `ui_test_drive`.
- **Mai provato su un telefono vero né su un camper vero**: GPS, sensori e vibrazione del motore sono tutti simulati in Chrome del computer. Da provare sul Pixel: guidare oltre 10 km/h e rallentare; motore acceso con il telefono sul supporto (guardare la riga «Vibrazione» in Diagnostica con il motore spento e acceso); memorizzare un piano con i bip attivi.

---

## [1.8] — 2026-12-08 — Piano di riferimento anche con il telefono in piedi (sul cruscotto)

**Richiesta (2026-12-08):** «Vorrei poter creare un piano di riferimento anche con il telefono quasi verticale per permettere l'utilizzo su un cruscotto.»

**Che cosa lo impediva nella V1.7.1:** «Memorizza piano» accettava solo il telefono quasi piatto (schermo entro circa 25° dall'orizzontale), altrimenti rispondeva «Appoggia il telefono in piano, con lo schermo verso l’alto.». Inoltre beccheggio e rollio si leggono da «Parte alta del telefono verso», che ha senso solo con il telefono sdraiato.

**File ufficiale:** `DonkeyLevel_V1.8.html` — 621.539 byte (4.541 più della V1.7.1) — SHA-256 `cd69c76749590ad3a51f6765eb1b1cbff1236a4c432fa4e0f4c6c54c7b930b37`. È identico, byte per byte, a `release/index.html` e a `index.html` nella radice. La V1.7.1 è in `archivio/DonkeyLevel_V1.7.1.html` (intatta). Cache del service worker: `donkey-level-v1.8`. **Non dichiarata stabile.**

### Che cosa cambia per l'utente
- **Telefono piatto (schermo entro ~25° dall'orizzontale): tutto come prima**, stesso calcolo e stessi piani.
- **Telefono in piedi o inclinato oltre ~25°** (per esempio sul supporto del cruscotto), con il telefono sorgente: «Memorizza piano» ora funziona. Il piano salva l'**orientamento intero** del telefono in quel momento e da lì in poi beccheggio e rollio si misurano rispetto a quello, con qualunque angolo di inclinazione.
- **Solo in verticale** (decisione dell'utente, 2026-12-08 14:14: «è sicuro che la parte alta del telefono punterà verso il muso del camper… Se girato in wide mode chiaramente non funzionerà ma va bene così. In wide mode chiediamo di impostare un altro piano»): parte alta in su verso il muso, schermo verso il posto di guida.
  - Telefono in piedi ma girato di lato: non si memorizza, «Con il telefono in piedi il piano si memorizza solo in verticale: parte alta in su, verso il muso, e schermo verso il posto di guida.»
  - Nella vista «Orizzontale fisso» con il telefono in piedi: non si memorizza, «In orizzontale il piano si memorizza solo con il telefono piatto.»
  - Nella vista «Orizzontale fisso» con un piano da cruscotto attivo, nella scheda Livella: «Il piano “…” è fatto con il telefono in piedi e vale solo in verticale. In orizzontale memorizza un altro piano con il telefono piatto.» (le letture in quel caso non valgono).
- **Avviso di precisione** (richiesto dall'utente), dopo il salvataggio: «Piano “…” memorizzato e attivo. Con il telefono in piedi è meno preciso di un piano fatto con il telefono piatto, ma si può usare: tienilo sempre in verticale, con lo schermo dritto verso il posto di guida.»
- In verticale, con un piano da cruscotto attivo, non compare più l'avviso «Appoggia il telefono in piano…» nella scheda Livella.
- Istruzioni in Piani, passo 2: aggiunta la frase «Sul cruscotto può stare anche in piedi, in verticale, con lo schermo verso il posto di guida (meno preciso del telefono piatto).»
- Telefono a faccia in giù: come prima, non si memorizza.
- Sensori esterni: nulla cambia (il piano da cruscotto vale solo con il telefono).

### Cambia nel codice (`src/template.html`, 47 righe aggiunte e 9 tolte rispetto alla V1.7.1)
- Blocco `CORE`: `dashMatrix(g)` (orientamento del telefono dal "su" misurato e dalla normale allo schermo), `sanitizeDash(m)` (accetta solo rotazioni vere), `chassisUp` usa `plane.dash` se c'è e la sorgente è il telefono.
- `capturePlane`: con il telefono non piatto prova `dashMatrix` (rifiutato nella vista orizzontale o con il telefono girato di lato); il piano salvato ha un campo in più, `dash` (tabella 3×3). `ref` e gli altri campi restano come prima.
- `sanitizePlane`: tiene `dash` se è valido; un piano con `dash` valido è accettato anche se `ref` non è quasi verticale. **La chiave del salvataggio `camper-in-piano.v1` e il campo `app` della copia di sicurezza non cambiano.**
- `sensorNote`: con un piano da cruscotto attivo niente avviso «in piano» in verticale, e l'invito a memorizzare un altro piano nella vista orizzontale.
- Sei testi nuovi o cambiati, ognuno con la sua voce inglese (`EN`).

### Interpretazioni da confermare
- «Avanti» si ricava dalla direzione dello schermo (verso il posto di guida); con il telefono in verticale coincide con «parte alta verso il muso», come ha detto l'utente.
- «Girato di lato» vuol dire: la gravità pesa più sull'asse corto del telefono che su quello lungo.
- La soglia: si passa al piano da cruscotto quando lo schermo è a più di ~25° dall'orizzontale (`DASH_MAX_Z` = 0,9, la stessa soglia che prima rifiutava il piano).

### Limiti noti
- **Supporto girato verso il centro dell'abitacolo:** una parte del beccheggio finisce nel rollio. Girato di 20°, 3° di beccheggio danno circa 1° di rollio. Va tenuto con lo schermo dritto verso il retro del camper.
- **Supporto inclinato di lato:** errore piccolo (circa 0,2–0,4° su pendenze di 8–10° con il supporto storto di 5–12°).
- **Copia di sicurezza in una versione vecchia:** un piano da cruscotto importato nella V1.7.1 o prima viene scartato o letto male (le versioni vecchie non conoscono `dash`).
- **Vibrazioni:** sul cruscotto il telefono può vibrare più che sul tavolo; il controllo del movimento è quello di sempre.

### Prove
- `node tests/run-all.mjs`: tutti i controlli superati, con il file nuovo `tests/test-dash.mjs` (38 controlli: telefono piatto escluso, alzato da 30° a 100° in verticale e in orizzontale, supporto storto, zero nel punto di salvataggio, «Parte alta» ignorata, sensore esterno, copia di sicurezza).
- `node tests/mutation-check.mjs`: tutte le 167 mutazioni rilevate.
- Nel browser `tests/ui/ui_test_dash.py` (nuovo): telefono in piedi con sensori finti, piano memorizzato, 2,0° e 1,5° letti giusti e uguali al telefono piatto, riapertura, copia di sicurezza, faccia in giù, telefono girato di lato, vista orizzontale (avviso e rifiuto), inglese.
- Serie completa nel browser (`python3 tests/ui/run-ui.py`, Chromium 1243): 19 file su 20 superati. In `ui_test_terrain.py` 6 controlli di contrasto del tema chiaro falliscono (icona del terreno spenta, 4,41:1 invece di 4,5:1): **falliscono uguali sulla V1.7.1** con lo stesso Chromium, quindi non vengono da questa modifica; non corretti (fuori dalla richiesta).
- **Mai provato su un telefono vero né su un cruscotto vero**: tutto è Chrome del computer con sensori finti. Da provare sul Pixel: memorizzare il piano sul supporto con il camper in piano, poi controllare con una livella a bolla o con il telefono piatto sul pavimento.

---

## [1.7.1] — 2026-12-07 — Il pulsante INFO accanto a «Token Mapbox»: come avere il token (revisione piccola della V1.7)

**Richiesta (2026-12-07, 22:53, con una schermata delle Impostazioni della V1.7 e una freccia a destra dell'etichetta «TOKEN MAPBOX»):** «Ora creiamo una revisione 1,7 senza documentazione e senza test (mi raccomando non servirà fare troppi test, magari solo quello di visualizzazione del popup) facciamo solamente un puslantino di istruzioni nel punto indicato in figura. Quando si preme INFO si apre popup con le istruzioni di seguito : Creare l'account Mapbox e ottenere il token / 1. Vai alla registrazione: Apri [account.mapbox.com/auth/signup/](https://account.mapbox.com/auth/signup/) dal browser. / 2. Inserisci i dati: Compila username, email e password, poi accetta i termini di servizio. / Nota sulla carta di credito: per il piano gratuito standard (Pay-as-you-go con soglia gratuita mensile fino a 100.000 richieste Tilequery), di norma basta confermare l'indirizzo email senza dover inserire metodi di pagamento. / 3. Conferma l'email: Apri la mail ricevuta da Mapbox e clicca sul link di verifica. / 4. Copia il token dalla Dashboard: Appena entri su console.mapbox.com (o nella sezione Tokens / Access tokens): / Trovi subito il riquadro Default public token con una stringa che inizia con pk.eyJ1.... / Clicca sull'icona Copy per copiarlo e inseriscilo nel riquadro di Ciuchino Level! Funziona!» (testo dell'utente con i suoi errori di battitura; gli a capo sono resi con «/»).

**Come l'ho letta** (nessuna domanda all'utente: la richiesta era chiara):
1. **Un pulsante «INFO»** nel punto della freccia: nella riga dell'etichetta «Token Mapbox», a destra. Sta dentro il riquadro del token, che si apre con l'interruttore della tolleranza automatica: si vede quindi solo con l'interruttore acceso (com'era nella schermata dell'utente).
2. **Un tocco apre un popup** con le istruzioni **nel testo dell'utente, parola per parola**: titolo, i quattro passi, la «Nota sulla carta di credito» dentro il passo 2, i due punti dentro il passo 4. «account.mapbox.com/auth/signup/» è un vero collegamento (si apre fuori dall'app, in una scheda nuova).
3. **«Senza documentazione e senza test… magari solo quello di visualizzazione del popup»:** per la V1.7.1 non è stato scritto nessun documento (`README.md`, `RIPARTIRE_QUI.md`, `PROJECT_STATE.md`, `FILES.md`, `STORICO_VERSIONI.md` e `docs/` sono rimasti quelli della V1.7; **questa voce è stata scritta il 2026-12-08, per il pacchetto di passaggio**, su richiesta dell'utente) e le prove sono quelle mirate elencate sotto: **la serie completa non è stata rifatta**.
4. **L'inglese è mio** (l'utente ha dato solo l'italiano): una voce per ogni riga del popup, «Info» per il pulsante.

**File ufficiale:** `DonkeyLevel_V1.7.1.html` — 616.998 byte (6.764 più della V1.7) — SHA-256 `3d3784367249483584b7209d21d8bb16fd1493f115583d573c95d112bc11a797`. È identico, byte per byte, a `release/index.html`. La V1.7 è in `archivio/DonkeyLevel_V1.7.html` (intatta, 610.234 byte, SHA-256 `1afc9833ffd45c9b3daf5be341c0015d7c1da7921343b722dbee5b6d8445d481`). **Non dichiarata stabile** (l'utente non l'ha chiesto): l'ultima versione dichiarata stabile resta la V1.3.3.

### Che cosa vede e che cosa fa l'utente
- **Il pulsante:** «INFO» (in inglese «Info») con un cerchio con la «i», alto almeno 44 px, con bordo e testo del tema (contrasto del testo almeno 4,5:1), alla destra dell'etichetta e allineato al bordo destro del campo. Per i lettori di schermo si chiama «Info: come ottenere il token Mapbox» («Info: how to get the Mapbox token»). È un vero pulsante (`type=button`): **non scrive niente nel telefono, non chiama Mapbox, non invia moduli**.
- **Il popup** «Creare l’account Mapbox e ottenere il token» («Create a Mapbox account and get the token»): elenco numerato con i titoli dei passi in grassetto, testo da 16 px; **un solo pulsante «Chiudi»** («Close»), sempre in vista. Si chiude anche con **Esc** e con un **tocco fuori** (dopo mezzo secondo, come le altre domande); il fuoco torna su INFO; l'app sotto resta ferma (`inert`); con Tab il fuoco gira fra il collegamento e «Chiudi». Se lo schermo è basso (telefono in orizzontale, 320 px) **scorre solo il corpo**, con il dito o con la tastiera, e «Chiudi» resta in vista.
- **Il collegamento** `account.mapbox.com/auth/signup/` va a capo **solo dopo una barra**, mai in mezzo a una parola (un `<wbr>` dopo ogni barra); si apre in una scheda nuova, con `rel="noopener noreferrer"`.
- Tutto il resto dell'app e delle Impostazioni: come nella V1.7.

### Cambia nell'app (`src/template.html`: 77 righe aggiunte e 6 tolte rispetto alla V1.7; 3.867 righe in tutto, 71 più della V1.7)
- **HTML:** l'etichetta del token passa da `<label class="field"><span class="lbl">…</span><input …></label>` a `<div class="field"><div class="lblrow"><label class="lbl" for="fMbToken">Token Mapbox</label><button class="infobtn" id="mbInfo" …>…</button></div><input id="fMbToken" …></div>`: il campo, il suo `id`, i suoi gestori e il collegamento etichetta-campo (`for`) restano come prima; in `#dlg` c'è un contenitore nuovo, `#dlgRich` (nascosto).
- **CSS:** `.lblrow`, `.infobtn` (con `:active` e il disegno), `.dlgcard.rich`, `.dlgrich` con i suoi elenchi, grassetti, nota e collegamento; tutto con le variabili del tema (nessun colore fisso).
- **`openDialog`:** nuova opzione `rich` (una funzione che riempie `#dlgRich` al posto del testo semplice; `aria-describedby` passa al corpo); `close()` lo svuota; il Tab ora scorre su tutti i pulsanti e collegamenti della finestra. **Senza `rich` le altre domande sono quelle di prima** (provato: l'attivazione e «Salvare la nuova tolleranza?»).
- **Nuovo:** `TOKEN_SIGNUP`, `tokenInfoBody(box)`, `openTokenInfo()` e il gestore `$('#mbInfo').addEventListener('click', openTokenInfo)`. Il popup è costruito con `createElement` e `textContent` (nessun `innerHTML`). **Sta dopo `openDialog`, fuori dal tratto «Terreno: il servizio»** che `test-terrain.mjs` esamina e in cui la scritta «console.» è vietata (il testo del popup contiene «console.mapbox.com»).
- **Dizionario inglese `EN`: 16 voci in più** (460), più la voce del piè di pagina cambiata.
- **Piè di pagina** «versione 1.7.1» (HTML e `EN`); **`sw.js`:** cache `donkey-level-v1.7.1`; **`package.json`:** versione 1.7.1. **Non toccati:** il calcolo, il blocco `TERRAIN` e il suo controllatore, il neon, i sensori, il tema, il manifest, le quattro icone, il popup per iPhone e iPad, «Dona con PayPal» e «Dillo ad un amico!» (`release/` differisce da quello della V1.7 solo in `index.html` e in `sw.js`, dove cambia il nome della cache; controllato byte per byte).

### Cambia nel progetto (non nell'app)
- **Nomi:** cartella `DonkeyLevel-V1.7.1/`, file ufficiale `DonkeyLevel_V1.7.1.html`, ZIP `Donkey-Level-V1.7.1.zip` (16.997.775 byte, SHA-256 `737c859482aeffe145f1cb7893ca7556bb91a59609e59bae42d8584e5b02d8e6`, 119 file); la V1.7 ufficiale va in `archivio/DonkeyLevel_V1.7.html`.
- **`SHA256SUMS.txt`** rifatto (36 voci) e **`tools/verify-release.mjs`** (nome del file ufficiale, elenco dell'archivio).
- **Test adattati al nome e alla versione:** `tests/ui/_paths.py` (file ufficiale), `tests/ui/pwa_test.py` (cache), `tests/ui/ui_test_support.py` (piè di pagina in italiano e in inglese).
- **Test nuovo:** `tests/ui/ui_test_terrain.py`, scenario **`info`** (il 18°): la riga «Token Mapbox · INFO» e il popup a tre larghezze (320, 360 e 412 px) con tema scuro e chiaro, in italiano e in inglese, più due telefoni in orizzontale (640 × 360 e 915 × 345); testo parola per parola, collegamento, a capo, contrasti, misure, scorrimento, Tab, dito (con eventi di tocco veri, dopo aver controllato che lo stesso gesto muova la pagina), «Chiudi», Esc e tocco fuori; aprire e chiudere il popup non scrive nel telefono, non chiama Mapbox e non dà errori; le altre domande sono quelle di prima. Corretto anche un selettore dello scenario `lang` (l'etichetta del token ora sta in un `<label class="lbl">` dentro un `<div class="field">`).

### Non cambia (di proposito)
- **Il calcolo dei cunei, il rosso, l'arancione, il consiglio in grigio, il neon e la tolleranza automatica** (tabelle, 15 secondi, consenso, token): il pulsante INFO non fa niente da solo.
- **Nessun token nel codice** e nessuna richiesta nuova a Mapbox (il collegamento si apre fuori dall'app, solo se l'utente lo tocca).
- **La V1.7, la V1.6 e la V1.3.3 stabile** (cartelle e ZIP): non toccate (impronte controllate prima e dopo). **Nessun repository creato, niente pubblicato.**

### Prove (mirate, come chiesto: «non servirà fare troppi test»)
Tutte **simulazioni su un computer** (Google Chrome for Testing 153.0.8010.12 con Playwright 1.63.0, Node v22.23.5, Python 3.13.18; GPS, orologio, sensori e Mapbox finti): **nessuna prova su un telefono vero né con Mapbox vero**.
- **Il 2026-12-07, sulla cartella della V1.7.1:** `node tests/run-all.mjs` (**491** controlli in 9 file, come nella V1.7: le parti pure non sono cambiate; `test-i18n.mjs` controlla anche le 16 voci nuove); nel browser `ui_test_terrain.py`, scenari `info` (**236**), `settings_layout` (**12**) e `lang` (**28**), `ui_test_support.py` (**146**), `pwa_test.py` (**20**) e `ui_test_v13.py` (**112**, perché è cambiato `openDialog`); lo ZIP estratto in una cartella nuova: impronte (36 file), ricostruzione identica alla release, 491 controlli dei calcoli, estrazione uguale alla cartella.
- **Il 2026-12-08, su una copia del pacchetto di passaggio:** le stesse prove del browser con gli **stessi numeri**, più `ui_test_install.py` (**119**), `ui_test_share.py` (**100**) e `ui_test_lang.py` (**187**), che prima non erano stati rilanciati: tutte superate (in tutto 276 controlli degli scenari di `ui_test_terrain.py` e 684 degli altri file). Anche `node tools/verify-release.mjs` (36 file coincidono), `node tools/build.mjs --check` (identica alla release) e `node tests/run-all.mjs` (491) sono a posto.
- **Lo scenario `info`:** il pulsante e il popup in 12 combinazioni (320, 360 e 412 px × tema scuro e chiaro × italiano e inglese); tastiera, dito e le tre chiusure (pulsante, Esc, tocco fuori) in due di queste e nei due telefoni in orizzontale (640 × 360 e 915 × 345); infine le altre domande dopo il popup.
- **Due trappole dei test, non dell'app, trovate e corrette durante la prova:** (a) il gesto di scorrimento «sintetico» di Chrome (`Input.synthesizeScrollGesture`) in questo ambiente non muove nemmeno la pagina: la prova del dito usa eventi di tocco veri (`Input.dispatchTouchEvent`) e controlla prima che lo stesso gesto faccia scorrere la pagina delle Impostazioni; (b) con il telefono in orizzontale basso (915 × 345) il dito partiva sopra «Chiudi»: ora resta dentro il corpo del popup. Inoltre il testo «console.mapbox.com» del popup faceva scattare il divieto della scritta «console.» di `test-terrain.mjs`: il codice del popup è stato messo fuori dal tratto che quel test esamina (il test non è stato toccato).
- **Non rifatti:** vedi il limite 4.

### Limiti, detti chiaramente
1. **La «Nota sulla carta di credito» è probabilmente inesatta e non è stata cambiata** (è testo dell'utente, riportato parola per parola). Le pagine di Mapbox lette il 2026-12-07 dicono: senza carta l'iscrizione dà un **accesso di prova** con limiti molto più bassi (Tilequery: 10.000 richieste al mese; un solo token, che non si può creare né ruotare; raggiunto il limite si perde l'accesso a tutte le API finché non si aggiunge un metodo di pagamento); con un metodo di pagamento l'account è Pay-as-you-go e la soglia gratuita Tilequery è di **100.000 richieste al mese** (poi 1,50 $ ogni 1.000). La frase dice che per il piano con le 100.000 gratuite «di norma basta confermare l'indirizzo email»: è vera per l'accesso di prova, non per quel piano. Questo chiude anche il limite 5 della voce «1.7» («non ho potuto verificare quante richieste gratuite al mese dia il piano gratuito»). Proposta, **non applicata**: «senza carta di credito Mapbox dà un accesso di prova con limiti più bassi; per il piano standard Pay-as-you-go, con fino a 100.000 richieste Tilequery gratuite al mese, serve un metodo di pagamento.» Fonti: <https://docs.mapbox.com/accounts/guides/signup/>, <https://docs.mapbox.com/accounts/guides/demo-access/>, <https://www.mapbox.com/pricing>.
2. **Il collegamento non è mai stato aperto davvero** (la prova controlla indirizzo, scheda nuova e `rel`: aprirlo vuol dire andare su un sito vero). L'indirizzo compare nei risultati di ricerca come pagina di registrazione di Mapbox; `console.mapbox.com` e la pagina dei token sono nella loro guida. **L'icona «Copy» e la scritta «Default public token» non ci sono nella guida e non le ho viste in una schermata vera**: con l'accesso di prova la guida parla di «trial token».
3. **Simulazioni su un computer, nessuna prova su un telefono vero:** non si è visto come appare il pulsante, come si legge il popup (testo da 16 px) né come scorre con il dito sul Pixel; il dito è provato con eventi di tocco simulati.
4. **Serie di prove e documenti non rifatti:** non sono stati rilanciati la serie completa nel browser (18 file; V1.7: 2.285 controlli), le 167 rotture, le 20 del popup dell'asino e le 20 del tema, né la prova di aggiornamento (`upgrade_from_1_6.py` è ora obsoleta: cita `donkey-level-v1.7`). `ui_test_install.py` e `ui_test_v7.py` controllano solo che il piè di pagina contenga «versione 1.7»: vale anche per 1.7.1, ma non distinguono le due versioni. I documenti, tranne questo registro, sono ancora quelli della V1.7.
5. **L'inglese del popup è mio**, mai riletto da un madrelingua.
6. **Il pulsante c'è solo con il riquadro del token aperto** (interruttore acceso), che è dove lo indicava la schermata dell'utente; per mostrarlo anche con l'interruttore spento serve un'altra modifica.

### Interpretazioni da confermare (si cambiano con poco)
1. **Dove sta INFO:** dentro il riquadro del token, a destra dell'etichetta (come nella schermata), quindi solo con l'interruttore acceso.
2. **Il nome del pulsante:** «INFO» con una «i» in un cerchio (in inglese «Info»).
3. **Come si chiude:** un solo pulsante «Chiudi», più Esc e il tocco fuori (l'utente non l'aveva detto).
4. **Il collegamento** si apre in una scheda nuova; il testo del popup scorre se non sta nello schermo.

---

## [1.7] — 2026-12-07 — La tolleranza automatica dal terreno (Mapbox Tilequery v8), spenta di serie

**Richiesta (2026-12-07, 09:58):** «Utilizziamo  Mapbox Tilequery v8: per implementare la tolleranza automatica sulla app Donkey level quando il veicolo è fermo . Nel menu deve esserci il toggle "tolleranza " auto" oppure off (off di default con il nostro slide selezionalibile oppure grigio se auto attivo ) e sulla pagina con il camper in caso di “auto“ si deve vedere il terreno rilevato con icone a tema ( devi fare una ricerca per conoscere le risposte che puoi ottenere dal servizio di Mapbox e creare le icone, se ricevi risposta inattesa usa una icona "?" e tolleranza di settaggio default o ultimo selezionato) a seconda della qualità della strada si vedrà aumentare o diminuire la tolleranza automatico nella bolla. Se tocco l'icona del terreno spengo il sevizio automatico e la tolleranza torna alla tolleranza da impostazione. Se lo tocco lo riaccendo (come se fossi in impostazioni) direi che potremmo fare delle icone stilizzate a tema che facciano subito capire se disconnesso, o piano (studia tu tramite le risposte che puoi ottenere) la tolleranza potrebbe andare da 0,5 dell'asfalto a 1,5 del molto disconnesso al valore massimo in caso di terreno roccioso (se esistente sul servizio Mapbox v8).  La richiesta a Mapbox deve avvenire dopo 15 secondi tra una e l'altra. Se non c'è rete mettiamo il simbolo di no rete»

**Come l'ho letta** (nessuna domanda all'utente: «studia tu»):
1. **Un interruttore in Impostazioni**, «Tolleranza automatica (dal terreno)», **spento di serie**. Spento: il cursore della tolleranza funziona come sempre. Acceso: il cursore resta ma diventa **grigio e fermo** (la tolleranza la decide il terreno), con una riga che lo spiega.
2. **Sulla pagina del camper un'icona del terreno**, con il suo nome e la tolleranza, che si vede **solo se il servizio è stato acceso** (con il servizio mai acceso la pagina è identica a quella della V1.6). L'anello tratteggiato della bolla e tutto ciò che dipende dalla tolleranza (verde, arancione, rosso, centimetri, neon, la bolla di Bray) usano la tolleranza del terreno.
3. **Che cosa risponde Mapbox (ricerca, `docs/TERRENO_MAPBOX.md`):** Tilequery su `mapbox.mapbox-streets-v8` dà gli elementi della mappa vicini a un punto, con la distanza (0 = il punto è dentro). **Il layer delle strade (`road`) non ha un campo «asfaltata o no»** (ha classe, tipo, struttura, senso unico, pedaggio); le **piste** (`track`) hanno un grado da 1 a 5 (solido → molle) preso da OpenStreetMap; il layer delle aree (`landuse`) ha 20 classi, fra cui `parking`, `sand`, `rock`, `wood`, `scrub`, `grass`, `park`, `agriculture`. Quindi **la roccia e la sabbia esistono nel servizio** (come aree), l'asfalto no come dato ma come «strada carrabile o parcheggio», e il «molto dissestato» come pista di grado 4-5, bosco o macchia.
4. **Sei terreni**, dal più liscio al più duro, e una tolleranza ciascuno: **Asfalto ±0,5°** (asfalto o parcheggio) · **Ghiaia ±0,8°** (sterrato compatto: pista di grado 1-2) · **Terra o erba ±1,0°** (pista di grado 3 o senza grado, prato, parco, campo) · **Sabbia ±1,2°** · **Dissestato ±1,5°** (pista di grado 4-5, bosco, macchia) · **Roccia ±2,0°** (il massimo che l'app ammette). Gli estremi (0,5, 1,5 e «il massimo») sono dell'utente; **0,8, 1,0 e 1,2 e l'assegnazione di ogni classe sono scelte mie.**
5. **Risposta inattesa → icona «?»** e tolleranza di quella delle impostazioni (l'ultima scelta a mano): risposta vuota (nessuna strada né area vicina), formato diverso dallo schema, errore 401/403 (token rifiutato o limitato a un altro indirizzo), 429 (troppe richieste), altro errore, token mancante.
6. **Un tocco sull'icona spegne l'automatico** (la tolleranza torna a quella delle impostazioni; l'icona resta, tratteggiata, con «Auto spento»); un altro tocco lo **riaccende** (come l'interruttore in Impostazioni: le due cose sono lo stesso interruttore).
7. **Mai due richieste a meno di 15 secondi**, qualunque cosa succeda (anche con accendi/spegni ripetuti, «Prova il token», errori e nuovi tentativi). **Senza rete** compare l'icona «nessuna rete» (barre sbarrate); lo stesso, con un'icona sua, senza GPS o con il GPS debole («niente GPS») e a camper in movimento o in attesa della prima posizione («in attesa»): in tutti questi casi vale la tolleranza delle impostazioni.

**File ufficiale:** `DonkeyLevel_V1.7.html` — 610.234 byte (41.278 più della V1.6) — SHA-256 `1afc9833ffd45c9b3daf5be341c0015d7c1da7921343b722dbee5b6d8445d481`. È identico, byte per byte, a `release/index.html`. La V1.6 è in `archivio/DonkeyLevel_V1.6.html` (intatta, 568.956 byte, SHA-256 `7b7c1c6b07adab18e1f2bcb380ba938d947da7be59d37a8b23604ba1c4968bd2`). **Non dichiarata stabile** (l'utente non l'ha chiesto): l'ultima versione dichiarata stabile resta la V1.3.3.

### Che cosa vede e che cosa fa l'utente

| | V1.6 | V1.7 |
|---|---|---|
| Tolleranza della bolla | cursore, ±0,2° … ±2° (di serie ±0,7°) | **cursore** oppure **automatica dal terreno** (interruttore in Impostazioni, spento di serie) |
| Icona del terreno sulla pagina del camper | — | **nome e tolleranza** in una riga sopra il disegno (in orizzontale a schermo fisso: in alto a sinistra del disegno), 11 stati: sei terreni, «?», «niente GPS», «senza rete», «in attesa», «auto spento» |
| Anello tratteggiato della bolla | la scala della bolla è il maggiore fra 3° e 3 volte la tolleranza scelta | con un terreno: **scala fissa a fondo corsa 4°**, così l'anello **cresce da ±0,5° a ±2°** (6,1 · 9,8 · 12,3 · 14,7 · 18,4 · 24,5 unità del disegno); in tutti gli altri stati come nella V1.6 |
| Richieste a Mapbox | — | con camper **fermo** (velocità del GPS sotto 1 m/s e posizioni degli ultimi 8 secondi quasi uguali — 5-12 m secondo la precisione — da almeno 3 secondi), pagina **visibile**, rete, GPS migliore di 30 m: **una ogni 15 secondi al più**; da fermo nello stesso punto (entro 10 m) si **riusa** la risposta; dopo errori di fila l'attesa sale a 30 e poi a 60 s; dopo un 429, 60 s; senza risposta in 10 s si lascia perdere |
| Che cosa lascia il telefono | — | token e coordinate (5 decimali) verso `api.mapbox.com`; **niente cookie, niente cache, risposte non salvate**; il token non entra nella copia di sicurezza |

### Cambia nell'app (`src/template.html`: 532 righe aggiunte e 13 tolte rispetto alla V1.6; 3.796 righe in tutto, 519 più della V1.6)
- **Blocco nuovo `TERRAIN`** (puro, senza pagina e senza rete, quindi provabile in Node): costanti (`TERRAIN_GAP_MS = 15000`, raggio 25 m, 30 elementi, ecc.), le tabelle dei sei terreni (`TERRAIN_TOL`, `TERRAIN_NAME`, `TERRAIN_DESC`), la lettura della risposta (`terrainClassify`: strade `TERRAIN_ROAD_PAVED`, piste `TERRAIN_TRACK`, aree `TERRAIN_LANDUSE` e il loro ordine), la distanza fra due punti, l'età e la precisione della posizione, «fermo / in moto» (`terrainStill`), l'attesa (`terrainGap`: 15, 15, 30, 60 s), «è ora di chiedere?» (`terrainDue`), che cosa mostrare (`terrainView`) e quale tolleranza usare (`terrainTol`), l'indirizzo della richiesta (`terrainUrl`: punto con 5 decimali, `radius=25&limit=30&dedupe=true&layers=road,landuse`) e il controllo del token (`pk.` sì; `sk.` e `tk.` mai).
- **Controllatore** (nello script principale): stato `terr`; una richiesta alla volta, `fetch` con `cache: 'no-store'` e `credentials: 'omit'`, interrotta dopo 10 s; controllo ogni secondo e a ogni nuova posizione; la posizione arriva dal GPS del telefono in **alta precisione**, **solo** con servizio acceso e pagina visibile (in secondo piano si ferma e riparte da sola); 401/403 fermano il servizio (icona «?») finché il token non cambia; **«Prova il token»**: una richiesta a un punto fisso (Roma), mai alla posizione dell'utente, con gli stessi 15 secondi.
- **Impostazioni:** il riquadro «Tolleranza automatica (dal terreno)» (interruttore, campo del token, «Prova il token», stato, nota sui dati © Mapbox © OpenStreetMap); cursore grigio e fermo con l'automatico acceso; **la prima volta** una domanda spiega che cosa si manda a Mapbox («Attiva» / «Annulla»; senza «Attiva» non parte niente). Il **salvataggio** ha una chiave nuova, `terrain` (`on`, `btn`, `ok`, `token`), **a parte da `settings`**: i dati della V1.6 si leggono come prima e, finché il servizio non si accende, il salvataggio **non cambia**. «Ripristina» spegne il servizio e **tiene il token**.
- **Tolleranza efficace:** `terrCfg()` dà a `computeLifts`, al neon, al banner e alla bolla di Bray la tolleranza del terreno (o quella delle impostazioni se non c'è un terreno). **`computeLifts`, `idealPlan`, il neon e il resto del calcolo non sono stati toccati.** Nel disegno e negli avvisi cambiano altre tre righe: la scala della bolla (l'anello, sopra) e **il ritmo dei bip di richiamo**, che ora si regola sulla stessa tolleranza (`alertsTick` riceve la tolleranza che vale adesso: quella del terreno se c'è un terreno riconosciuto, altrimenti quella delle impostazioni, quindi **con il servizio spento niente cambia rispetto alla V1.6**). Il cambio dei bip l'ho notato **dopo** la serie principale di prove: ha una prova propria, aggiunta dopo (scenario `alerts`, §3.5 del verbale); del neon e del raglio **con un terreno riconosciuto** non c'è una prova propria (ricevono lo stesso oggetto di impostazioni del calcolo).
- **Icone:** 11 icone stilizzate in SVG (una per ogni stato), ognuna con i tratti del tema (nessun colore fisso), dentro un pulsante di 44 px di altezza; sono nel codice, non ci sono immagini.
- **Dizionario inglese `EN`:** **60 voci in più**: **444 voci** (erano 384). `test-i18n.mjs` controlla anche i nomi dei terreni (`TERRAIN_NAME`, `TERRAIN_DESC`).
- **Piè di pagina** «versione 1.7» (HTML e `EN`); **`sw.js`:** cache `donkey-level-v1.7`; **`package.json`:** versione 1.7. **Il service worker non tocca le richieste verso altri indirizzi:** Mapbox non finisce mai nella memoria dell'app (provato). **Manifest, quattro icone, sensori, Bluetooth, USB, raglio, tema, lingue, popup iPhone/iPad, «Dona con PayPal» e «Dillo ad un amico!»: non toccati** (provato: `upgrade_from_1_6.py`).

### Cambia nel progetto (non nell'app)
- **Nomi:** cartella `DonkeyLevel-V1.7/`, file ufficiale `DonkeyLevel_V1.7.html`, ZIP `Donkey-Level-V1.7.zip`; la V1.6 ufficiale va in `archivio/DonkeyLevel_V1.6.html`.
- **Test dei calcoli** (`run-all`: **491** controlli, erano 365): nuovo `test-terrain.mjs` (**126**: tabella dei terreni, lettura delle risposte, risposte inattese, token, fermo o in moto, una richiesta ogni 15 secondi in simulazioni di 10-20 minuti); `test-i18n.mjs` adattato.
- **Rotture di prova:** `mutation-check.mjs` ora ha **167** rotture (63 di prima + 104 sul blocco `TERRAIN`); 167 su 167 fanno fallire almeno un controllo.
- **Test nel browser:** nuovo `tests/ui/ui_test_terrain.py` (**353** controlli in 17 scenari, in `run-ui.py`: predefinito, accensione, i sei terreni, tocco, 15 secondi anche con accendi/spegni ripetuti, camper in movimento, rete, GPS, risposte inattese, effetto sul verde, sull'arancione e sull'anello della bolla, ciclo di vita, copia di sicurezza, lingue, schermi stretti, impostazioni, orizzontale, ritmo dei bip) con **GPS, orologio e Mapbox finti**; aggiornati `ui_test_install.py`, `pwa_test.py`, `ui_test_v7.py`, `ui_test_support.py` e `_paths.py` (numero di versione). **Serie completa nel browser: 2.285 controlli in 18 file.**
- **Prova dell'aggiornamento dalla V1.6** (`tests/ui/upgrade_from_1_6.py`, **59** controlli; sostituisce `upgrade_from_1_5.py`): con i dati salvati dalla V1.6 la V1.7 si comporta come la V1.6 (piano, impostazioni, tema, colori identici), il servizio è spento, il salvataggio guadagna solo la chiave `terrain` quando lo si accende, Mapbox non finisce mai nella memoria dell'app, e una copia di sicurezza della V1.6 si ripristina.
- **`SHA256SUMS.txt`** rifatto (35 voci); **documenti:** nuovo `docs/TERRENO_MAPBOX.md` (ricerca, tabelle, icone, licenza, limiti), nuovi `docs/verifiche/2026-12-07_V1.7.md` e il confronto `docs/verifiche/2026-12-07_V1.7_differenze-template.diff`, 7 schermate nuove; aggiornati `README.md`, `RIPARTIRE_QUI.md`, `STORICO_VERSIONI.md`, `PROJECT_STATE.md`, `FILES.md` e questo registro.

### Non cambia (di proposito)
- **Il calcolo dei cunei, il rosso, l'arancione, il consiglio in grigio, il neon** (soglie, margini, isteresi), la tolleranza di serie (0,7°) e il cursore (0,2° … 2°): quello che cambia è **solo quale tolleranza arriva al calcolo**.
- **Il servizio è spento di serie e senza token non parte**: chi non lo accende vede e ottiene esattamente quello che otteneva con la V1.6 (provato).
- **Nessun token nel codice:** l'app non ne porta uno. Ognuno usa il proprio, pubblico (`pk.…`), e ne risponde con il proprio account Mapbox.
- **La V1.6 consegnata** (cartella e ZIP) e la V1.3.3 stabile: non toccate (impronte controllate prima e dopo). **Nessun repository creato, niente pubblicato.**

### Limiti, detti chiaramente
1. **Non ho mai chiamato il servizio vero di Mapbox.** Serve un token dell'utente e il mio ambiente non raggiunge `api.mapbox.com`. Le prove usano **risposte finte, scritte secondo lo schema documentato** da Mapbox (collezione di elementi con `properties.tilequery.distance`, `layer` e i campi `class`, `type`). Se Mapbox risponde in modo un po' diverso, l'app mostra «?» e usa la tolleranza delle impostazioni: non sbaglia in silenzio, ma il servizio **potrebbe mostrare «?» più spesso del previsto**. Va provato con un token vero.
2. **Il layer delle strade non dice com'è il fondo.** Ogni strada carrabile è «asfalto», anche se è sterrata e mappata come `street` o `service`: l'app dice «asfalto» (±0,5°, **la tolleranza più severa**) dove ne basterebbe una più larga: sbaglia **nel verso severo** (chiede più precisione del necessario), non in quello incauto; le piste di grado 1-5 e le aree (sabbia, roccia, bosco, prato) sono i soli casi in cui il fondo si distingue. Le aree di città (residenziale, commerciale, industriale, ecc.) sono presunte asfaltate: anche questo sbaglia, se mai, **nel verso severo**.
3. **È una stima dalla mappa, non una misura:** i dati sono di OpenStreetMap (categorie decise da volontari), non lo stato reale del terreno oggi (fango, buche, erba alta). Quando in un punto c'è sia una strada vicina sia un'area che lo contiene, **vince la strada entro pochi metri** (8-15 m, secondo la precisione del GPS): può sbagliare in un verso o nell'altro.
4. **Licenza di Mapbox:** ho letto i termini del 21 luglio 2026; **quelli del 20 ottobre 2026 non sono riuscito ad aprirli**. Le clausole sull'uso «a bordo di veicoli» sono **ambigue** per un'app su un camper fermo: **è una decisione dell'utente** (`docs/TERRENO_MAPBOX.md`, §6). Obblighi rispettati dall'app: **attribuzione** («© Mapbox © OpenStreetMap», sulla pagina e in Impostazioni), **consenso dell'utente** (la domanda della prima accensione) e **risposte non salvate**. Il token pubblico del conto dell'utente può essere **limitato a un indirizzo** (consigliato): con il file aperto da `file://` un token limitato non funziona.
5. **Costi:** ogni richiesta è fatturata da Mapbox, al massimo 4 al minuto (240 all'ora di uso continuo a camper fermo). **Non ho potuto verificare** quante richieste gratuite al mese dia oggi il piano gratuito (la pagina dei prezzi non si è aperta). Consiglio: un limite di spesa e un token limitato all'indirizzo dell'app.
6. **Batteria:** con l'automatico acceso e l'app visibile il GPS è in alta precisione, ininterrottamente: **non l'ho misurato** su un telefono; si ferma con l'interruttore o con un tocco sull'icona.
7. **Una scelta mia che si discosta dalla lettera della richiesta:** da fermo nello stesso punto (entro 10 m) l'app **riusa la risposta** invece di richiederla ogni 15 secondi: le 15 secondi sono il minimo fra due richieste, non un obbligo di farne una ogni 15. Si cambia con una riga (`TERRAIN_MOVE_M`).
8. **Senza rete l'icona è «nessuna rete» e vale la tolleranza delle impostazioni, anche se esisteva una risposta recente.** Per nascondere del tutto l'icona si spegne l'interruttore in Impostazioni (con un tocco sull'icona resta, tratteggiata, «Auto spento»).
9. **Simulazioni su un computer, nessuna prova su un telefono vero né con un token vero:** non si è visto su un telefono quanto si legge l'icona al sole, come risponde Mapbox in un parcheggio o su una pista, quanto consuma la batteria, né se i sei terreni e le loro tolleranze sono comodi sul camper.
10. **Il piè di pagina dell'app dice ancora «i dati restano su questo telefono».** Vale per i dati salvati (piani, impostazioni), ma con la tolleranza automatica accesa **la posizione (5 decimali) e il token vanno a Mapbox**: lo dicono la domanda della prima accensione, la nota sotto l'icona e il testo in Impostazioni. **Il piè di pagina non è stato cambiato** (è un testo dell'utente, e cambiarlo vuol dire rifare le prove): se l'utente vuole, si corregge.

### Interpretazioni da confermare (si cambiano con poco)
1. **Le tre tolleranze intermedie** (Ghiaia 0,8°, Terra 1,0°, Sabbia 1,2°) e **l'assegnazione delle classi di Mapbox ai sei terreni** (`TERRAIN_TOL`, `TERRAIN_TRACK`, `TERRAIN_LANDUSE`): scelte mie, una riga ciascuna.
2. **Il riuso della risposta entro 10 m** (limite 7 sopra) e i **15 secondi come minimo**, non come cadenza.
3. **Un tocco sull'icona la lascia sulla pagina** (tratteggiata): l'utente aveva scritto «se lo tocco lo riaccendo»; per farla sparire si usa l'interruttore in Impostazioni.
4. **Il consenso alla prima accensione** (una domanda con «Attiva»): non richiesto, l'ho aggiunto perché i termini di Mapbox chiedono il consenso dell'utente finale e perché le coordinate escono dal telefono.
5. **Il token è dell'utente e non è nel codice:** se l'utente preferisce che la app ne porti uno (con le conseguenze sulla licenza e sui costi), è una decisione sua.

---

## [1.6] — 2026-12-06 — La tolleranza conta davvero: neon e centimetri «per entrare in piano», e il consiglio in grigio quando si è già in verde

**Richiesta (2026-12-06, 21:17):** «Penso di avere trovato una logica errata, te la spiego. Se non è possibile mettere il camper in piano sappiamo che non indica nemmeno il numero di cunei necessari e il neon è rosso . Ma se aumento la tolleranza per definire che il camper è in piano non vedo avvicinarsi la possibilità di mostrare quanti cunei possono bastare... Anzi a volte si passa da rosso a verde senza vedere nemmeno arancione. Penso che punti sempre e comunque al centro ma se aumento la tolleranza dovrei anche poter accontentarmi di avere un camper meno in piano (magari terreno molto accidentato. Inoltre dovrebbe continuare a mostrare comunque quanti cunei sarebbero consigliati per arrivare ad una tolleranza bassa anche quando diventa ok. Magari rimane verde ma ancora consigliamo quanti cunei sarebbe meglio alzare.» (testo com'è, con i suoi errori di battitura).
**Come l'ho letta:** l'utente ha ragione, e sono **due difetti con la stessa causa**: il calcolo puntava sempre al **centro perfetto** (0° e 0°), qualunque tolleranza fosse scelta.
1. **Rosso, arancione e centimetri.** Il rosso («non è possibile mettere in piano») e i centimetri che l'app mostrava quando i cunei scelti non bastano («oltre il cuneo») erano quelli **per arrivare al centro**: alzando la tolleranza non cambiava niente. E poiché il verde si avvicinava (la tolleranza cresce) mentre il rosso restava fermo, **la fascia arancione si restringeva** fino a quasi sparire (con ±2° e i cunei da 4-7-10 cm: **1,7°** di fascia): per questo «si passa da rosso a verde senza vedere nemmeno arancione». Ora contano i centimetri che servono per **entrare nella tolleranza** (il suo bordo): con una tolleranza larga serve meno, il rosso comincia più in là e l'arancione resta largo.
2. **In verde, il consiglio per stare meglio.** Con una tolleranza larga il camper diventa verde (giustamente: ci si accontenta), ma l'app non diceva più niente. Ora, **restando verde**, se la tolleranza scelta è più larga di ±0,5°, l'app mostra **in grigio** quali ruote alzare, e di quanto, per scendere entro **±0,5°**: sulle ruote, in un elenco con il titolo «Per stare ancora meglio (±0,5°)» e con una seconda riga nel banner. **Il neon resta spento** e il banner resta «In piano»: è un consiglio, non un obbligo.
**Decisioni dell'utente** (due domande fatte in app, la sera del 2026-12-06): *come mostrare il consiglio in verde* → «**mostrare quanti cm sarebbero ancora consigliati in grigio**»; *a quale tolleranza «bassa» puntare* → prima «quella fissa 0,7», poi, alle 21:41 (a lavoro già cominciato): «**Ci ho ripensato … Direi quella da 0,5**». Vale **±0,5° fisso** (`IDEAL_TOL = 0.5`): non c'è un cursore.

**File ufficiale:** `DonkeyLevel_V1.6.html` — 568.956 byte (5.262 più della V1.5) — SHA-256 `7b7c1c6b07adab18e1f2bcb380ba938d947da7be59d37a8b23604ba1c4968bd2`. È identico, byte per byte, a `release/index.html`. La V1.5 è in `archivio/DonkeyLevel_V1.5.html` (intatta). **Non dichiarata stabile** (l'utente non l'ha chiesto): l'ultima versione dichiarata stabile resta la V1.3.3.

### Che cosa vede e che cosa fa l'utente

| | V1.5 | V1.6 |
|---|---|---|
| Da che inclinazione comincia il rosso (Fiamma Level Up 4-7-10, beccheggio con rollio a un terzo, camper 330 × 170 cm) | **3,71°** con qualunque tolleranza | **4,33°** (±0,5°) · 4,46° (±0,6°) · **4,59°** (±0,7°, di serie) · 4,98° (±1°) · 5,63° (±1,5°) · **6,28°** (±2°): sale con la tolleranza |
| Larghezza della fascia arancione (dalla tolleranza al rosso) | 3,2° con ±0,5° → **1,7°** con ±2° (si restringe) | 3,8° con ±0,5° → **4,3°** con ±2° (non si restringe) |
| Centimetri «oltre il cuneo» (i cunei scelti non bastano, ma il rosso non c'è ancora) | quelli per il **centro perfetto** | quelli per **entrare nella tolleranza**: p. es. gradino 3, passo 345 cm, ±2°, beccheggio 5,5°: la V1.5 dice **rosso**, la V1.6 **arancione con 21,2 cm** (provato nel browser, `upgrade_from_1_5.py`) |
| In verde con una tolleranza più larga di ±0,5° | niente | **cm in grigio** (ruote, titolo «Per stare ancora meglio (±0,5°)», seconda riga del banner), neon spento; compare solo se i cunei scelti portano davvero entro ±0,5°; con la tolleranza già ≤ ±0,5° non compare mai |
| Il consiglio quando si è fuori tolleranza (arancione) con i cunei che bastano | punta al centro | **uguale** (non è stato toccato: sotto, «Limiti») |

### Cambia nell'app (`src/template.html`: 81 righe aggiunte e 27 tolte rispetto alla V1.5; 3.277 righe in tutto, 54 più della V1.5)
- **Blocco `CORE`, `computeLifts`:** due costanti nuove, `IDEAL_TOL = 0.5` (° della «tolleranza bassa») ed `EDGE_IN = 0.1` (cm: 1 mm verso l'interno del bordo, perché l'arrotondamento al millimetro non riporti il camper fuori). Si calcolano `Rt` e `Pt`, le altezze che servono **per entrare nella tolleranza** di ciascun asse (`R − tr + EDGE_IN` e `P − tp + EDGE_IN`; zero se l'asse è già dentro), e per ciascuna ruota `lifts[k].edge` (come `raw`, ma sul bordo); `res.edge = Rt + Pt` è l'altezza sotto la ruota più bassa. **`raw` e `res.raw` restano quelli del centro perfetto.**
- **Quando i cunei scelti non bastano** (ramo «oltre»): le altezze mostrate sono quelle del bordo (`rawE`). **Il cuneo solo** è alto `hOne = 2·max(Rt, Pt)` (corregge metà di quell'altezza su ogni asse) e basta da solo quando lascia il camper a meno di `W_WEDGE` (30%) di tolleranza oltre il bordo; altrimenti si propone anche il secondo cuneo. (La prima stesura dava due cunei per una buca sola: la prova «buca da 25 cm» riusciva 0 volte su 72; con questa regola, 72 su 72.)
- **`neonNeed(res)`** = `res.edge` (nella V1.5 era `res.raw`). Il margine di 15 cm e l'isteresi di 2 cm **non cambiano**: `neonKind` è uguale.
- **Funzione nuova `idealPlan(u, cfg, prev)`** (pura, nel blocco `CORE`): `null` se la tolleranza scelta è ≤ `IDEAL_TOL`; altrimenti `computeLifts` con la tolleranza `IDEAL_TOL`, e dà il piano **solo** se il camper non è già dentro e i cunei scelti portano davvero entro `IDEAL_TOL` (`fit.e ≤ FIT`).
- **`renderCore`:** in verde, con tolleranza > `IDEAL_TOL`, si calcola il consiglio (`soft`) a meno che il camper sia già entro `IDEAL_TOL`; **isteresi**: da «già entro ±0,5°» si esce solo oltre ±0,625° (25% in più, come per il verde), così il consiglio non compare e sparisce a ogni misura (`wasIdeal`, `lastIdeal`). Le ruote da alzare hanno la classe `soft` (numero e gomma in grigio, gradini sotto), il banner ha **due righe**, sotto il camper c'è il titolo `.softh` e le righe `.lift.soft` (bordo tratteggiato, grigie), in ordine dalla più bassa. `renderNoSignal` e `applyLang` azzerano lo stato (`liftSig`, `wasIdeal`, `lastIdeal`).
- **CSS:** `.wheel.soft`, `.lift.soft`, `.softh` e il caso orizzontale (nello schermo fisso l'elenco non c'è, come per i consigli normali: restano i cm in grigio sulle ruote e la seconda riga del banner, che sta anche a 915 × 332).
- **Dizionario inglese `EN`:** **due voci in più** («Per stare ancora meglio (±{tol}°)» e «Per stare ancora meglio (±{tol}°): cm in grigio.»): **384 voci** (erano 382).
- **Piè di pagina** «versione 1.6» (HTML e `EN`); **`sw.js`:** cache `donkey-level-v1.6`; **`package.json`:** versione 1.6; **manifest, icone, sensori, Bluetooth, USB, raglio, tema, lingue, popup iPhone/iPad, «Dona con PayPal» e «Dillo ad un amico!»: non toccati.**

### Cambia nel progetto (non nell'app)
- **Nomi:** cartella `DonkeyLevel-V1.6/`, file ufficiale `DonkeyLevel_V1.6.html`, ZIP `Donkey-Level-V1.6.zip`; la V1.5 ufficiale va in `archivio/DonkeyLevel_V1.5.html`.
- **Test dei calcoli** (`run-all`: **365** controlli, erano 344): `test-core.mjs` **146** (erano 133: sezione 10 riscritta per il ramo «oltre» e le altezze del bordo, aspettative aggiornate nelle sezioni 13, 15 e 18, e la sezione 19 nuova sul suggerimento), `test-neon.mjs` **32** (erano 24: il «bisogno» è quello del bordo; il rosso comincia più in là con la tolleranza; la fascia arancione è larga almeno 3,5°; il bisogno cresce senza salti; 35.832 casi ricalcolati in modo indipendente). **Mutazioni: 63** (erano 48), le 15 nuove sono sul bordo (`Rt`/`Pt`, `EDGE_IN`, `res.edge`, `lifts[k].edge`), sul bisogno del neon, sul ramo «oltre» (altezze del centro, `hOne`, regola del secondo cuneo) e su `idealPlan` (tolleranza 0,7 invece di 0,5, senza il controllo della tolleranza, senza il controllo che i cunei bastino, calcolato con la tolleranza scelta).
- **Test nel browser:** nuovo `tests/ui/ui_test_ideal.py` (**78 controlli**, in `run-ui.py`): il consiglio in grigio, isteresi, quando non c'è, inglese e cambio di lingua, tema chiaro e scuro, orizzontale su sei misure di schermo, testi dentro le ruote, senza segnale. `ui_test_neon.py` adattato (**53 controlli**: nuove soglie del rosso e una sezione sulla tolleranza). Aggiornati anche `ui_test_v7.py`, `ui_test_lang.py` (con un controllo in più, per le due ruote in inglese) e `ui_test_v13.py`: avevano aspettative della V1.5 (vedi «Trappole trovate nei test»). Nuovo **`tests/ui/upgrade_from_1_5.py`** (**40 controlli**) al posto di `upgrade_from_1_4.py`: l'aggiornamento dalla V1.5 con piano, impostazioni e tema scelto già salvati, e il confronto con i **18 colori** di ognuno dei due temi.
- **`SHA256SUMS.txt`** rifatto (34 voci); **documenti:** nuovo `docs/verifiche/2026-12-06_V1.6.md` e il confronto `docs/verifiche/2026-12-06_V1.6_differenze-template.diff`, due schermate nuove (`17-consiglio-grigio-scuro.png`, `18-consiglio-grigio-chiaro.png`); aggiornati `README.md`, `RIPARTIRE_QUI.md`, `STORICO_VERSIONI.md`, `PROJECT_STATE.md`, `FILES.md` e questo registro.

### Non cambia (di proposito)
- **Il calcolo dei cunei che bastano** (funzione di costo, pesi, limiti: `W_SHORT`, `W_WEDGE`, `MARGIN`, …): quando i cunei scelti ci arrivano, il consiglio normale **punta ancora verso il centro**, scegliendo fra le combinazioni che stanno entro la tolleranza. È voluto: la richiesta riguardava il rosso, le altezze «oltre il cuneo» e il consiglio in verde; cambiare anche questo avrebbe modificato un comportamento già provato (vedi «Limiti»).
- **Il margine del neon (15 cm), l'isteresi (2 cm), l'isteresi del verde (25%), la tolleranza di serie (0,7°)**, i colori (identici a quelli della V1.5: provato), i nomi interni (`camper-in-piano.v1`, `camper-in-piano`), il tema, le due domande, il popup per iPhone e iPad, le due scelte «Dona con PayPal» e «Dillo ad un amico!», `SHARE_URL`. **Nessun repository creato, niente pubblicato.**
- **La V1.5 consegnata** (cartella e ZIP) e la V1.3.3 stabile: non toccate (impronte controllate prima e dopo).

### Limiti, detti chiaramente
1. **Il consiglio normale punta ancora al centro.** Con una tolleranza larga e i cunei che bastano, può proporre gradini più alti del necessario (resta dentro la tolleranza, ma più su di quanto servirebbe per entrarci). Si può cambiare in una versione futura se l'utente lo vuole.
2. **Rampa continua** (gradino 0): se per ±0,5° servirebbe più della rampa, il consiglio in grigio non c'è (le candidate della rampa sono del centro). Misurato: con la rampa da 12 cm e ±2° compare in ~77% dei casi in cui sarebbe possibile (soglia della prova: 70%).
3. **Cunei molto distanziati** (Fiamma Level Up Premium 7-13-17): a ±0,7° il consiglio in grigio compare di rado (~14% dei casi possibili), perché il primo gradino è già 7 cm e spesso porta fuori dal ±0,5°; sale all'**71%** a ±1°, 84% a ±1,5°, 86% a ±2°. Quando non c'è, **non si mostra niente** (meglio nessun consiglio che uno sbagliato).
4. **Gradini veri**: con i gradini il camper può restare un po' oltre il bordo calcolato (l'altezza è arrotondata al gradino); nel ramo «oltre» le altezze sono esatte, non a gradini (come prima).
5. **Vista orizzontale a schermo fisso:** l'elenco dei consigli non c'è (come per quelli normali); il consiglio si legge dai cm in grigio sulle ruote e dalla seconda riga del banner (provato su sei misure di schermo, fino a 915 × 332; dove l'app rimpicciolisce i testi a gradini (`c2` in poi) la seconda riga del banner potrebbe essere accorciata a una riga: non l'ho visto succedere).
6. **Simulazioni su un computer, nessuna prova su un telefono vero**: non si è visto su un telefono quanto si legge il grigio al sole, né il comportamento con i sensori veri (rumore, vibrazioni): l'isteresi è provata con un simulatore che aggiunge un po' di rumore.

### Interpretazioni da confermare (si cambiano con poco)
1. **±0,5° fisso**, non una nuova impostazione (scelta dell'utente); se un giorno serve, `IDEAL_TOL` diventa un valore salvato.
2. **Grigio e non verde né arancione**, e **neon spento**: è un consiglio, non un'azione richiesta (scelta dell'utente: «in grigio»).
3. **Il rosso comincia dove i cunei scelti + 15 cm non bastano per ENTRARE** nella tolleranza (non per il centro): con ±0,7° di serie il rosso parte a 4,59° invece di 3,71° (Fiamma 4-7-10, esempio sopra).
4. **1 mm verso l'interno del bordo** (`EDGE_IN`): mia scelta tecnica, per non uscire dalla tolleranza con l'arrotondamento al millimetro (trovata dalle prove: senza, i piani con la rampa finivano a 1,001-1,087 volte la tolleranza e le percentuali «a ciclo chiuso, al primo passaggio» scendevano, rampa 95% e 94%, Jumbo a 2 cunei 94,2%; con 1 mm tornano sopra le soglie, 98% e 95%).

### Trappole trovate nei test (non nell'app)
Le prove con il cursore della simulazione (`#simP`, passo 0,1°) **arrotondavano** i valori: 0,68° diventava 0,7°, cioè **sul bordo** della tolleranza di serie, e il camper risultava ora verde ora arancione per colpa del cursore, non dell'app. Le prove nuove portano il passo a 0,01° prima di assegnare il valore e usano valori lontani dai bordi. Un'altra: in `ui_test_ideal.py` una tolleranza salvata di **0,6° senza il campo `dv`** veniva portata a 0,7° dal passaggio dei dati della V1.3 (voluto: chi aveva il vecchio predefinito passa al nuovo), e il test si aspettava 0,6°; ora il test salva anche `dv`.

**Alla prima passata della serie nel browser fallirono 6 controlli in 3 file** (`ui_test_v7.py` 4, `ui_test_lang.py` 1, `ui_test_v13.py` 1): erano **aspettative scritte per la V1.5**, non difetti dell'app (verificato col codice, V1.5 contro V1.6, sugli stessi dati). (1) `ui_test_v7.py`: con 3° di beccheggio e i modelli Fiamma Level Up, Jumbo, Premium S e Thule (cunei che non bastano) le ruote posteriori dovevano mostrare **17,3 cm** (il centro); ora mostrano **13,4 cm**, quelli per entrare in ±0,7° (17,27 − 4,03 + 0,1, per eccesso al millimetro): è il cambiamento voluto. (2) `ui_test_lang.py`: con 2° e 2° ci si aspettava «Lift 2 wheels» (due ruote); ora basta **un** cuneo alto (15,2 cm) sotto la posteriore destra per entrare nella tolleranza, quindi «Lift 1 wheel» · «Needs more than the wedge: Rear right» (regola del cuneo solo, sopra); aggiornato, e aggiunto un controllo per le due ruote in inglese (3° e 0°). (3) `ui_test_v13.py`: con 0,65° e ±0,7° ci si aspettava la sola riga «Inclinazione entro ±0,7°. Fermati qui.»; ora c'è anche «Per stare ancora meglio (±0,5°): cm in grigio.» (0,65° è oltre ±0,5°). Ho cambiato **solo le aspettative** di quei controlli, mai l'app, e poi rifatto la serie da capo.

**Alla seconda passata fallì 1 controllo** (`ui_test_v7.py`, «Milenco con 2 cunei… (0,7° · 3,1°)») e la fermai a 11 file su 17: non era un difetto dell'app, ma un caso **sul confine fra due piani quasi pari**. Con i cunei Milenco (4 · 9 · 13 · 17,8 cm), solo 2 cunei, rollio 3,1° e beccheggio 0,7° (**uguale alla tolleranza**), il piano con 13,0 cm sotto la ruota posteriore destra e quello con 17,8 cm hanno punteggi di 1,60 e 1,64, e l'app tiene il piano di prima se è buono quasi quanto il nuovo: il rumore del sensore finto o il percorso dei valori fanno uscire l'uno o l'altro. Succede **anche con la V1.5** (misurato nell'app vera con Chrome, 30 prove: il piano da 17,8 cm è uscito 1 volta con la V1.5 e 0 volte con la V1.6; nel calcolo circa il 3% delle volte con tutte e due). Ho spostato quel caso a 0,6° · 3,0°, dove il piano è uno solo (30 prove su 30 nell'app vera, con 2 e con 3 cunei), ho aggiunto un controllo che accetta **tutti e due** i piani al confine, e ho rifatto **tutta** la serie da capo (terza passata: 1.932 controlli su 1.932, tutti superati, circa 20 minuti e mezzo).

### Verifiche
Tutte **simulazioni su un computer** (Chrome del computer che finge sensori, schermi e telefoni): **nessuna prova su un telefono vero**. Dettagli, orari e ambiente: `docs/verifiche/2026-12-06_V1.6.md`.

| Prova | Esito |
|---|---|
| `node tests/run-all.mjs` | **365** controlli superati (344 della V1.5 + 21 nuovi) |
| `node tests/mutation-check.mjs` | **63 su 63** rotture rilevate (48 + 15 sul bordo, il neon e il consiglio) |
| `python3 tests/ui/run-ui.py` (17 file) | **1.932 su 1.932** controlli superati in 17 file (terza passata, da capo, circa 20 minuti e mezzo; la prima ebbe 6 falliti per attese vecchie dei test, la seconda, fermata, 1 per un caso sul confine fra due piani: §«Trappole trovate nei test») |
| `python3 tests/ui/mutate-ios.py` | **20 su 20** rotture rilevate, ognuna per il motivo giusto |
| `python3 tests/ui/mutate-theme.py` | **20 su 20** rotture rilevate, ognuna per il motivo giusto |
| `python3 tests/ui/upgrade_from_1_5.py` (nuovo) | **40 su 40**: aggiornamento dalla V1.5 con dati salvati e tema scelto; con gli stessi dati a 5,5° e ±2° da rosso ad arancione, a 1,9° resta verde con il grigio |
| Impronte, ricostruzione, icone, sintassi | 34 file congelati ok; la build dai sorgenti è identica alla release; 5 icone su 5; 13 file Node e 25 file Python ok |
| Estrazione pulita dello ZIP provvisorio | impronte (34), ricostruzione, icone, sintassi, `run-all` (365), `mutation-check` (63 su 63), l'aggiornamento dalla V1.5 (40) e cinque file del browser (`ui_test_ideal`, `_neon`, `_v7`, `_lang`, `_v13`: 563 controlli): tutto superato, e l'estrazione è identica alla cartella di lavoro (senza `build/`, schermate e file generati); **non** la serie intera né le rotture del popup e del tema |

---

## [1.5] — 2026-12-06 — Tema chiaro o scuro, a scelta in Impostazioni (parte scuro)

**Richiesta (2026-12-06, 15:04):** «Mettiamo il toggle tema chiaro o scuro di default parte il tena scuro. Mettiamola sempre in impostazioni» (testo com'è, con «tena» e «Mettiamola»).
**Come l'ho letta:** un interruttore a **due** scelte, **Scuro** e **Chiaro**, in un riquadro nuovo **«Tema»** in Impostazioni (fra «Lingua» e «Visualizzazione»); l'app **parte sempre scura**; la scelta si **salva**. Non ho aggiunto una terza scelta «Automatico» (non richiesta): **dalla V1.5 il tema non segue più quello del telefono**, nemmeno se il telefono lo cambia mentre l'app è aperta.

**File ufficiale:** `DonkeyLevel_V1.5.html` — 563.694 byte (2.931 più della V1.4) — SHA-256 `5f232a1828f992886b5beb198b96a42d98a086a0ad34b6eeac814a38745a6919`. È identico, byte per byte, a `release/index.html`. La V1.4 è in `archivio/DonkeyLevel_V1.4.html`, **intatta** (`afa8a48b…f967`). Dei 7 file di `release/` cambiano `index.html`, `sw.js` e `manifest.webmanifest`; le **quattro icone sono identiche**.

### Che cosa vede e che cosa fa l'utente

| | V1.4 | V1.5 |
|---|---|---|
| Tema alla prima apertura | quello del telefono (chiaro se il telefono è in tema chiaro) | **sempre scuro** |
| Dove si cambia | non si poteva: solo con le impostazioni del telefono | **Impostazioni → Tema → Scuro / Chiaro** (lingua: Dark / Light) |
| Il telefono cambia tema con l'app aperta | l'app lo seguiva | non cambia niente |
| La scelta dopo la chiusura | — | resta (si salva con le altre impostazioni: `settings.theme`) |
| «Ripristina impostazioni predefinite» | — | **non** cambia il tema (come la lingua) |
| Copia di sicurezza | — | contiene il tema; **ripristinandola il tema di questo telefono non cambia** (come lingua e «Visualizzazione») |
| Colore della barra del browser | seguiva il telefono (due colori) | segue il tema scelto: `#0D1310` scuro, `#EDF1EC` chiaro |
| Schermata di avvio e barra di sistema dell'app installata (manifest) | `#EDF1EC` e `#16221C` | **`#0D1310` e `#0D1310`**: il manifest ha un solo colore e non può seguire l'interruttore; ho scelto lo scuro, che è quello di serie |

**Chi ha un telefono in tema chiaro e ha già la V1.4 vedrà l'app scura dopo l'aggiornamento**, finché non sceglie «Chiaro». È la conseguenza voluta di «di default parte il tema scuro», ma è un cambiamento visibile: sta scritto qui, in `PROJECT_STATE.md` (§10, n. 39) e nel messaggio di consegna.

### Cambia nell'app (`src/template.html`: 94 righe, più `sw.js` e il manifest)
- **Colori:** lo scuro è il `:root` di serie, il chiaro è `:root[data-theme="light"]`. **I valori sono quelli della V1.4**: i 18 colori di ciascuno dei due temi, letti dalla V1.4 e dalla V1.5 e confrontati (`upgrade_from_1_4.py`, parte E). Spariscono la regola `@media (prefers-color-scheme: dark)`, il `color-scheme: light dark` e le due `theme-color` con `media`; resta una sola `theme-color` e un solo `color-scheme`, che `applyTheme()` aggiorna.
- **Testa della pagina:** un piccolo script, prima del titolo e degli stili: se nel salvataggio c'è `settings.theme === 'light'` mette `data-theme="light"` su `<html>` prima del primo disegno (nessun lampo scuro). Qualunque errore (niente salvato, dati rovinati, memoria bloccata) → resta lo scuro.
- **Impostazioni:** il riquadro `#themePanel` con due pulsanti (luna «Scuro», sole «Chiaro»), `role="radio"` e `aria-checked` come «Lingua» e «Visualizzazione»; alti più di 44 px, il testo si legge in tutti e due i temi (contrasto ≥ 14:1).
- **Salvataggio (blocco puro `SETTINGS`):** `DEFAULTS.theme = 'dark'`, `THEMES = ['dark', 'light']` e `themeOf()`: **ciò che non è esattamente «dark» o «light»** (dati vecchi, rovinati, «Light», «auto», un numero…) **diventa scuro**. `sanitizeSettings` lo legge; il ripristino della copia di sicurezza e «Ripristina impostazioni predefinite» lo conservano, come la lingua.
- **Funzioni nuove:** `themeIcon`, `applyTheme` (`data-theme`, `color-scheme`, `theme-color`), `renderThemeUI`, `setTheme`; le chiamano `init()` e `applyLang()` (cambiando lingua i nomi del tema si traducono, il tema resta).
- **Dizionario inglese `EN`:** quattro voci in più (`Tema`, `Tema dell’app`, `Scuro`, `Chiaro` → *Theme*, *App theme*, *Dark*, *Light*): **382 voci** (erano 378).
- **Piè di pagina** «versione 1.5» (HTML e `EN`); **`sw.js`:** cache `donkey-level-v1.5`; **manifest:** `background_color` e `theme_color` → `#0D1310`; **`package.json`:** versione 1.5.

### Cambia nel progetto (non nell'app)
- **Nomi:** cartella `DonkeyLevel-V1.5/`, file ufficiale `DonkeyLevel_V1.5.html`, ZIP `Donkey-Level-V1.5.zip`; la V1.4 ufficiale va in `archivio/DonkeyLevel_V1.4.html`.
- **Test nuovi:** `tests/ui/ui_test_theme.py` (**206 controlli**, in `run-ui.py`), `tests/ui/mutate-theme.py` (**20 rotture** nel browser, a parte), **5 controlli** in `tests/test-pwa.mjs` (colori del tema e del manifest), **10 rotture** in `tests/mutation-check.mjs` (**48** in tutto); `tests/test-settings.mjs` e `tests/test-i18n.mjs` provano `THEMES`, `themeOf`, il tema di serie e le traduzioni nuove.
- **Test adattati:** dalla V1.5 il tema **non segue più** il `color_scheme` del browser di prova, quindi le prove che chiedevano il «chiaro» lo avrebbero girato in scuro senza accorgersene. Perciò `tests/ui/_paths.py` ha ora **`theme_script(tema)`**, usato da undici file del browser (`uihelp.py`, `ui_test2`, `_bray`, `_ext`, `_golandscape`, `_install`, `_land`, `_lang`, `_share`, `_support`, `_v13`) per far girare il «chiaro» quando serve; le prove senza un tema dichiarato (neon, iPhone, PWA) girano nel tema di serie, lo scuro. Cambiano anche i nomi di versione in `ui_test_install.py`, `ui_test_v7.py` e `ui_test_support.py` (piè di pagina «versione 1.5»), `pwa_test.py` (memoria `donkey-level-v1.5`), `_paths.py` (file ufficiale), `tools/verify-release.mjs` e `run-ui.py` (che ha anche il file nuovo `ui_test_theme`). **Tre file hanno inoltre un'attesa nuova**, perché in Impostazioni c'è «Tema» in più, al secondo posto: `ui_test_land.py` (i primi tre riquadri), `ui_test_v7.py` (l'ordine dei riquadri) e `ui_test_support.py` (l'elenco degli elementi della scheda). **La prima passata della serie li aveva fatti fallire per questo** (un controllo ciascuno: attesa vecchia dei test, non un difetto dell'app); corretti e rilanciati, passano (469, 132 e 146 controlli).
- **Tolti** (restano nella V1.4): `tools/verify-rename.mjs`, `tests/ui/layout_rename_check.py` e `tests/ui/upgrade_from_1_3_3.py`, che servivano solo al cambio di nome. **Nuovo** `tests/ui/upgrade_from_1_4.py` (**33 controlli**): l'aggiornamento dalla V1.4 con dati già salvati e con il telefono in tema chiaro.
- **`SHA256SUMS.txt`** rifatto: 33 voci (25 file congelati + 8 versioni archiviate) con intestazione nuova. **Documenti:** nuovo `docs/verifiche/2026-12-06_V1.5.md`, due schermate nuove (`docs/screenshots/15-tema-scuro.png` e `16-tema-chiaro.png`) e il confronto `docs/verifiche/2026-12-06_V1.5_differenze-template.diff`; aggiornati `README.md`, `RIPARTIRE_QUI.md`, `STORICO_VERSIONI.md`, `PROJECT_STATE.md`, `FILES.md` e questo registro.

### Non cambia (di proposito)
- **I colori** (identici a quelli della V1.4), i calcoli, i sensori, il neon, le due domande, le due scelte «Dona con PayPal» e «Dillo ad un amico!», il popup per iPhone e iPad (il velo è `rgba(8,14,11,…)` in tutti e due i temi), le icone.
- **I nomi interni:** `camper-in-piano.v1` (la chiave del salvataggio, che ora contiene anche `settings.theme`) e `camper-in-piano` (il campo `app` della copia di sicurezza). Chi aggiorna dalla V1.4 non perde niente: provato, il testo salvato resta identico finché non sceglie un tema.
- **`SHARE_URL`** e il repository GitHub dell'utente: non toccati; **nessun repository creato, niente pubblicato**.
- **La V1.4 consegnata** (cartella e ZIP del 2026-12-06) e la V1.3.3 stabile: non toccate (impronte controllate prima e dopo).

### Interpretazioni da confermare (si cambiano con poco)
1. **Due scelte, non tre.** Niente «Automatico»; se un giorno serve, `themeOf` e `applyTheme` si estendono con una riga e un `matchMedia`.
2. **Ordine «Scuro | Chiaro»** (lo scuro per primo, perché è quello di serie); la richiesta diceva «chiaro o scuro».
3. **«Ripristina» e la copia di sicurezza non cambiano il tema**, come per la lingua: scelta mia, per non far cambiare colore all'app a sorpresa.
4. **La schermata di avvio dell'app installata è scura** anche con il tema chiaro (il manifest non segue l'interruttore): chi sceglie «Chiaro» vede un breve fondo scuro all'apertura. **Non provato su un telefono.**
5. **Dopo l'aggiornamento** chi usava l'app con il telefono in tema chiaro la vede scura (sopra).

### Una trappola trovata nei test (non nell'app)
La prima versione di `theme_script()` scriveva il tema nel salvataggio all'apertura di ogni pagina. Misurato in due serie di prove (si apre l'app, si scrivono dei dati con `localStorage.setItem`, si ricarica la pagina): **8 volte su 120 e poi 18 su 100** il salvataggio preparato dalla prova **non veniva visto** dallo script, che lo sostituiva con uno senza piani; senza lo script l'app non perdeva mai niente (0 su 100). La memoria locale di Chrome non sempre vede subito una scrittura appena fatta dalla pagina precedente, e lo script legge prima di tutti, all'apertura della pagina; l'app legge più tardi. Riscritto: ora **non scrive niente**, aggiunge il tema a ciò che l'app legge quando parte (0 su 100). Senza questa correzione la serie nel browser avrebbe fallito a caso; il difetto non era dell'app, ma di un pezzo nuovo dei test.

### Verifiche
Tutte **simulazioni su un computer** (Chrome del computer che finge sensori, schermi e telefoni): **nessuna prova su un telefono vero**. Il browser di prova di oggi è Google Chrome for Testing 153.0.8010.12 (le versioni precedenti riportano Chromium 157.0.8103.78). A differenza della V1.4, **è stata rifatta tutta la serie**. Dettagli, orari e ambiente: `docs/verifiche/2026-12-06_V1.5.md`.

| Prova | Esito |
|---|---|
| `node tests/run-all.mjs` | **344** controlli superati (333 della V1.4 + 11 nuovi) |
| `node tests/mutation-check.mjs` | **48 su 48** rotture rilevate (38 + 10 sul tema) |
| `python3 tests/ui/run-ui.py` (16 file) | **1.845** controlli superati (1.639 della V1.4 + 206 nuovi). **Alla prima passata 3 sono falliti**: tre test aspettavano ancora l'ordine dei riquadri di Impostazioni della V1.4 (ora il secondo è «Tema»); non erano difetti dell'app. Corretta l'attesa (nessun controllo tolto né allentato), i tre file sono stati rilanciati da soli e passano. **La serie intera non è stata rilanciata dopo la correzione.** |
| `python3 tests/ui/mutate-ios.py` | **20 su 20** rotture del popup rilevate (7 minuti) |
| `python3 tests/ui/mutate-theme.py` (nuovo) | **20 su 20** rotture del tema rilevate |
| `python3 tests/ui/upgrade_from_1_4.py` (nuovo) | **33 su 33**: aggiornamento dalla V1.4 con dati salvati e telefono in tema chiaro |
| Impronte, ricostruzione, icone, sintassi | 33 file congelati ok; la build dai sorgenti è identica alla release; 5 icone su 5; 13 file Node e 24 file Python ok |
| Estrazione pulita dello ZIP provvisorio | impronte, ricostruzione, icone, sintassi, `run-all`, `mutation-check`, aggiornamento, `mutate-theme` e quattro file del browser (`ui_test_theme`, `_land`, `_v7`, `_support`: 953 controlli): tutto superato; **non** la serie intera né le rotture del popup |

---

## [1.4] — 2026-12-06 — Il nome «Donkey Level»: il prodotto, l'app e le schermate

**Richiesta (2026-12-06, 07:52):** «ho già visto che è troppo lungo. Cambio idea, rinominiamo il prodotto, l'app e tutti i riferimenti anche dentro le schermate in Donkey Level. Quando tradotto in italiano dentro l'app si legge Ciuchino Level ma se settata in inglese Donkey level. se in qualche parte dell'applicativo non si può tradurre il nome mostrato sarà Donkey Level»
**La richiesta di prima (07:37), che questa sostituisce:** «Quando si installa deve chimarsi Ciuchino Camper Level, tutti i riferimenti al vecchio nome devono essere rinominati così. riesci a farlo senza rifare test? ci sono pericoli?». Il nome «Ciuchino Camper Level» non è mai entrato nell'app; le due domande, però, hanno avuto risposta (sotto, «Le due domande»).
**L'app cambia soltanto nei nomi.** Nessun calcolo, nessun sensore, nessuna schermata nuova.

**File ufficiale:** `DonkeyLevel_V1.4.html` — 560.763 byte (302 più della V1.3.3) — SHA-256 `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967`. È identico, byte per byte, a `release/index.html`. La V1.3.3 stabile è in `archivio/DonkeyLevel_V1.3.3.html`, **intatta** (`d3f5ff26…7b6e`); le altre sei versioni sono rimaste in `archivio/` con il nome nuovo.
Dei 7 file di `release/` cambiano `index.html`, `sw.js` e `manifest.webmanifest` (solo nei nomi); le **quattro icone sono identiche** a quelle della V1.3.3.

### Dove si legge il nome

| Dove | Italiano | Inglese |
|---|---|---|
| Intestazione in alto (`<h1>`, a schermo in maiuscolo) | Ciuchino Level | Donkey Level |
| Piè di pagina | Ciuchino Level · versione 1.4 · i dati restano su questo telefono | Donkey Level · version 1.4 · your data stays on this phone |
| Pulsante in fondo a Impostazioni (`#supportBtn`) | Ti piace Ciuchino Level? | Like Donkey Level? |
| Titolo del menu «Condividi» (`shareApp`) | Ciuchino Level | Donkey Level |
| Titolo della pagina (`<title>`, la scheda del browser) | **Donkey Level** (non si traduce) | Donkey Level |
| Nome dell'app installata (manifest: `name` e `short_name`) | **Donkey Level** (non si traduce) | Donkey Level |

Dove il nome non si può tradurre perché è scritto una volta sola (il titolo della pagina e il manifest, che ha una sola lingua) è «Donkey Level», come ha chiesto l'utente. Il resto segue la lingua scelta in Impostazioni (l'app parte in italiano e non sceglie la lingua da sola).

### Cambia nell'app
- **`src/template.html`**, in 8 punti e basta: il `<title>`; il `<h1>`; la riga del piè di pagina nell'HTML e la sua voce inglese; il dizionario `EN`, che ha **una voce in più** (`'Ciuchino Level': 'Donkey Level'`, per l'intestazione e per il menu «Condividi»: **378 voci**, erano 377) e la voce del pulsante («Like Donkey Level?»); il titolo del menu «Condividi», che prima era scritto fisso «Ciuchino Level» e ora è `t('Ciuchino Level')`, quindi **segue la lingua**; e **due commenti nuovi** che avvertono di non rinominare i nomi interni (sopra `LS_KEY` e sopra `exportData`). Nessuna riga di codice in più o in meno.
- **`src/pwa/manifest.webmanifest`**: `name` e `short_name` → «Donkey Level» (prima «Camper in Piano» e «In Piano»). **`src/pwa/sw.js`**: il commento e il nome della cache (`donkey-level-v1.4`, prima `camper-in-piano-v1.3.3`).
- Nient'altro: **`tools/verify-rename.mjs`** lo dimostra (sotto, «Verifiche»).

### Cambia nel progetto (non nell'app)
- **Nomi:** la cartella (`DonkeyLevel-V1.4/`), il file ufficiale (`DonkeyLevel_V1.4.html`), le sette copie in `archivio/` (`DonkeyLevel_V1.0.html` … `_V1.3.3.html`; la V1.3.3 stabile vi è stata spostata dalla radice **senza cambiarla**), l'immagine originale dell'icona (`src/assets/originali/donkey-level-originale.png`) e `package.json` (nome `donkey-level`, versione 1.4, descrizione).
- **Strumenti:** `tools/verify-release.mjs` (nome del file ufficiale, versione 1.4, la V1.3.3 fra le archiviate: **32 impronte**), `tools/build.mjs`, `tools/make_donkey.py` e `tools/make_icons.py` (commenti e due percorsi); **nuovo `tools/verify-rename.mjs`** (il confronto con la V1.3.3).
- **Test che citano i nomi** (cambiano solo i nomi e le versioni attese): `tests/test-pwa.mjs`, `tests/test-i18n.mjs`, `tests/run-all.mjs`, `tests/ui/run-ui.py`, `_paths.py`, `pwa_test.py`, `pwa_subpath_test.py`, `ui_test_install.py`, `ui_test_v7.py`, `ui_test_share.py` (il titolo del menu «Condividi» in inglese ora è «Donkey Level»), `ui_test_support.py` e `ui_test_lang.py`, che ha **tre controlli in più** (da 183 a 186): l'intestazione e il titolo della pagina in italiano («CIUCHINO LEVEL» / «Donkey Level»), in inglese («DONKEY LEVEL», piè di pagina «Donkey Level · version…», titolo «Donkey Level») e di nuovo in italiano. Inoltre in `test-i18n.mjs` e `ui_test_lang.py` il vecchio nome «Camper in Piano» non è più tra i testi che restano uguali in inglese: ora si controlla che nell'app non ci sia più.
- **Due prove nuove, a parte** (non sono in `run-ui.py`): `tests/ui/upgrade_from_1_3_3.py` (**24 controlli**: l'aggiornamento dalla V1.3.3 con dati già salvati) e `tests/ui/layout_rename_check.py` (**58 controlli**: l'intestazione e il pulsante «Ti piace…?» in italiano e in inglese, a cinque larghezze e in orizzontale). La prima ha bisogno della cartella `release/` della V1.3.3 (si passa come argomento).
- **`SHA256SUMS.txt`** rifatto: 32 voci (25 file congelati + 7 versioni archiviate), con un'intestazione nuova.
- **Documenti:** nuovo `docs/verifiche/2026-12-06_V1.4.md`; aggiornati `README.md`, `RIPARTIRE_QUI.md`, `STORICO_VERSIONI.md`, `PROJECT_STATE.md` (§0, §2, §9, §10 n. 20, 28, 36, 37 e 38, §10.1 n. 12, §11 n. 31 e 32, §12, §13 n. 1, 5, 9, 13 e 16, §14), `FILES.md` e questo registro.

### Non cambia (di proposito)
- **I nomi interni:** `camper-in-piano.v1` (la chiave con cui l'app salva piani e impostazioni nel telefono) e `camper-in-piano` (il campo `app` della copia di sicurezza). Un «trova e sostituisci» su «camper-in-piano» avrebbe fatto **perdere** ai telefoni i piani già salvati e reso impossibile ripristinare le copie di sicurezza vecchie. Provato: dopo l'aggiornamento il testo salvato nel telefono è identico a prima e una copia della V1.3.3 si ripristina nella V1.4.
- **L'identità dell'app installata:** `start_url` e `scope` restano `./`, il manifest non ha `id`: per Chrome è la stessa app, cambiano solo il nome e il nome breve.
- **`SHARE_URL`** (`https://tlprogames-blip.github.io/App_Livella_Pva_V2/`): è l'indirizzo del repository GitHub dell'utente; l'assistente non l'ha toccato né ha creato o cambiato alcun repository.
- **Le icone** (stesso contenuto, byte per byte), **le schermate** in `docs/screenshots/` (mostrano ancora «Camper in Piano» in alto: non sono state rifatte) e le voci vecchie di questo registro e di `PROJECT_STATE.md`, che dicono i nomi di allora.
- **La V1.3.3 stabile consegnata** (cartella e ZIP del 2026-12-06): non è stata toccata (impronte controllate prima e dopo il lavoro).

### Le due domande dell'utente («riesci a farlo senza rifare test? ci sono pericoli?»)
**Senza rifare i test?** Senza rifare **tutta** la serie, sì; senza rifare **niente**, no. Si sono rifatti i controlli che leggono i nomi o che il cambio poteva toccare, e si è dimostrato per costruzione che il resto non è cambiato (sotto, «Verifiche»). Non si sono rifatti: cinque file del browser che non leggono i nomi (`ui_test_ext`, `ui_test_bray`, `ui_test_neon`, `ui_test_golandscape`, `ui_test_v13`: 349 controlli) e le 20 rotture del popup (`mutate-ios.py`); per questo la V1.4 **non** è dichiarata stabile.
**Pericoli?** Questi, in ordine di gravità:
1. **Perdere i dati salvati** rinominando i nomi interni (sopra): evitato, e provato con un aggiornamento vero (simulato) con un piano e delle impostazioni già salvati.
2. **Il nome dell'icona cambia in ritardo** sui telefoni dove l'app è già installata. Secondo la documentazione di Chrome il browser controlla il manifest al più una volta ogni 24 ore e applica un cambio di nome all'aggiornamento dell'app installata (di norma a app chiusa, telefono in carica e in Wi-Fi). Con una nuova installazione il nome è subito quello nuovo. **Non provato su un telefono vero.**
3. **Il nome lungo non ci stava.** «Ciuchino Camper Level» (21 lettere) in una bozza scartata mandava a capo il titolo sotto i 412 pixel e spingeva giù le misure di circa 35 pixel. L'utente ha poi scritto «ho già visto che è troppo lungo» e ha scelto due nomi più corti. Con «Ciuchino Level» e «Donkey Level» l'intestazione **non è mai più alta di prima** (misurata a 320, 360, 390, 412 e 448 pixel, in italiano e in inglese, e in orizzontale con tutti gli 11 testi del segnalino).
4. **Il nome si legge in due modi:** l'icona e la scheda del browser dicono «Donkey Level», l'app in italiano «Ciuchino Level». È voluto (le regole dell'utente), ma può sembrare un'incoerenza.
5. **Il titolo del menu «Condividi» ora segue la lingua** (prima era sempre «Ciuchino Level»): una piccola novità non richiesta, necessaria per dire «Donkey Level» in inglese.
6. **La cache cambia prefisso** (`camper-in-piano-` → `donkey-level-`): sicuro, perché il service worker nuovo cancella tutte le memorie con un altro nome; provato (resta solo `donkey-level-v1.4`).
7. **Dove il vecchio nome resta:** nei nomi interni (invisibili), nelle schermate e nelle voci storiche dei documenti, e nel nome e nell'indirizzo del repository GitHub (`App_Livella_Pva_V2`), che decide l'utente.

### Limiti e interpretazioni
1. **«Tradotto in italiano» / «settata in inglese»** è stato letto come: la lingua scelta in Impostazioni (italiano o inglese). L'app non sceglie la lingua da sola.
2. **«Dove non si può tradurre»** è stato letto come: dove il nome è scritto una volta sola e non cambia con la lingua dell'app, cioè il titolo della pagina e il manifest (nome e nome breve dell'app installata). Lì è «Donkey Level».
3. **Anche il pulsante «Ti piace…?» in inglese** dice ora «Like Donkey Level?» (l'utente ha chiesto «tutti i riferimenti anche dentro le schermate»).
4. **Il titolo del menu «Condividi»** è tradotto come il resto (era fisso): scelta dell'assistente, non richiesta in modo esplicito.
5. **Il nome dell'icona** (l'immagine) non è stato toccato: le icone sono identiche a prima.
6. **Restano simulazioni su un computer.** Il nome sull'icona e il suo aggiornamento sul telefono, e l'installazione con il nome nuovo, **non sono stati visti su un telefono vero** (`PROJECT_STATE.md` §10, n. 38). Il popup per iPhone e iPad e il link PayPal restano come per la V1.3.3 (n. 32–33).
7. **Nulla è stato pubblicato né creato** su GitHub o altrove dall'assistente: i file sono stati consegnati come ZIP.

### Verifiche
Comandi, ambiente, orari e righe originali: `docs/verifiche/2026-12-06_V1.4.md`. Tutte eseguite sulla cartella di lavoro; quelle veloci anche su un'estrazione pulita dello ZIP provvisorio (codice identico a quello finale).
- **La V1.4 differisce dalla V1.3.3 solo per i nomi:** `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3` → `index.html` (8 sostituzioni), `manifest.webmanifest` (2) e `sw.js` (2) coincidono con la V1.4 **byte per byte**, e le quattro icone sono identiche. Le sostituzioni sono scritte a mano nello strumento e ognuna deve comparire il numero di volte dichiarato.
- **Impronte e ricostruzione:** `node tools/verify-release.mjs` → 32 file su 32; `node tools/build.mjs --check` → i 7 file ricostruiti dai sorgenti coincidono con `release/`; `python3 tools/make_icons.py` con l'immagine rinominata → le 5 immagini coincidono con quelle congelate. Sintassi: 14 file Node e 23 file Python.
- `node tests/run-all.mjs` → **333 controlli** in 8 file. `node tests/mutation-check.mjs` → **38 rotture su 38 rilevate**.
- **Nel browser, 10 file su 15: 1.290 controlli superati** (`ui_test2` 60, `ui_test_land` 469, `ui_test_install` 119, `ui_test_v7` 132, `ui_test_lang` 186, `ui_test_share` 100, `ui_test_support` 146, `ui_test_ios` 31, `pwa_test` 20, `pwa_subpath_test` 27). Non rifatti: `ui_test_ext` 84, `ui_test_bray` 63, `ui_test_neon` 46, `ui_test_golandscape` 44, `ui_test_v13` 112 (349 in tutto) e `mutate-ios.py` (20 rotture).
- **Aggiornamento dalla V1.3.3** (`upgrade_from_1_3_3.py`, **24 su 24**): vecchia memoria cancellata (resta `donkey-level-v1.4`), salvataggio identico, piano e impostazioni di prima, «Ciuchino Level» e «versione 1.4» letti, manifest «Donkey Level», app aperta senza rete, copia di sicurezza della V1.3.3 ripristinata nella V1.4. **Intestazione** (`layout_rename_check.py`, **58 su 58**): mai più alta di prima, titolo su una riga, nessun taglio.
- **Cartelle e ZIP della V1.3.3 stabile e delle versioni precedenti** (V1.0 … V1.3.3): nessuna è cambiata (impronte controllate prima e dopo; `docs/verifiche/`, §7).
- **Limite:** sono simulazioni su un computer (`PROJECT_STATE.md` §10, n. 32–33, 36 e 38).

---

## [1.3.3 stabile] — 2026-12-05/06 — La V1.3.3 chiusa come versione stabile; il progetto si chiama «Ciuchino Camper Level»

**Richiesta (2026-12-05, 22:29):** «chiudiamo questa versione come stabile. Rinominiamo tutto il progetto Ciuchino Camper Level. creiamo uno zip dettagliato per poter cocludere questa chat e iniziarne una nuova in futuro. aggiorna tutti i file necessari a creare lo storico della versione stabile, prima esegui tutti i controlli necessari poi consegnami il file di progetto»
**L'app non cambia.** Nessuna riga dell'app è stata toccata: è la V1.3.3 consegnata poco prima. Cambiano il **nome del progetto**, i nomi dei file, alcuni strumenti e test, e i documenti.

**File ufficiale:** `CiuchinoCamperLevel_V1.3.3.html` (prima: `CiuchinoLevel_V1.3.3.html`) — 560.461 byte — SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`. È identico, byte per byte, a `release/index.html` e alla V1.3.3 consegnata (stesse impronte).
Le sei versioni precedenti restano **intatte** in `archivio/`, con il nome nuovo (`CiuchinoCamperLevel_V1.0.html` … `CiuchinoCamperLevel_V1.3.2.html`); le loro impronte (`SHA256SUMS.txt`) sono le stesse di prima.
I 7 file di `release/` (e quindi il pacchetto per GitHub Pages) sono **identici** a quelli della V1.3.3 consegnata: chi li ha già pubblicati non deve ricaricare niente.

### Che cosa significa «stabile»
- La V1.3.3 **non si modifica più** (`PROJECT_STATE.md`, §11, n. 31): il file ufficiale, `release/`, `src/template.html`, `src/pwa/`, `src/assets/` e `src/fonts/` sono fermati dalle 31 impronte di `SHA256SUMS.txt`, controllate da `node tools/verify-release.mjs`. Ogni cambiamento dell'app, anche solo un testo, è una **nuova versione**, preparata in una **cartella nuova** copiando questa; la V1.3.3 stabile va in `archivio/` della nuova.
- È stata chiusa **dopo aver rifatto tutte le prove**, comprese quelle lunghe che alla consegna della V1.3.3 non erano state rilanciate (vedi «Verifiche»).

### Cambia nel progetto (non nell'app)
- **Il nome del progetto è «Ciuchino Camper Level»** (prima: «Ciuchino Level»). Nomi nuovi: la cartella (`CiuchinoCamperLevel-V1.3.3-STABILE/`), lo ZIP (`Ciuchino-Camper-Level-V1.3.3-STABILE.zip`), il file ufficiale, le sei copie in `archivio/`, l'immagine originale dell'icona (`src/assets/originali/ciuchino-camper-level-originale.png`) e il `name` di `package.json` (`ciuchino-camper-level`). Tabella dei nomi vecchi e nuovi: `STORICO_VERSIONI.md`, §3.
- **Strumenti e test che citano i nomi:** `package.json` (nome, descrizione, nuovo comando `test:mutation-ios`), `tools/build.mjs` e `tools/make_donkey.py` (solo commenti), `tools/make_icons.py` (commento e due percorsi), `tools/verify-release.mjs` (nome del file ufficiale e un commento), `tests/ui/_paths.py` (`OFFICIAL_HTML`). Nient'altro, in questi file, è cambiato.
- **`SHA256SUMS.txt`** rifatto: 31 voci, **le stesse impronte** di prima, con i nomi nuovi e un'intestazione nuova.
- **Nuovo `tests/ui/mutate-ios.py`**: rompe di proposito 20 punti del popup dell'asino in una copia temporanea di `release/index.html` e controlla che `ui_test_ios.py` fallisca **per il motivo giusto** (circa 10 minuti; non fa parte di `run-ui.py`).
- **`tests/mutation-check.mjs`**: da 26 a **38 rotture** (12 nuove sul riconoscimento di iPhone e iPad e sul popup); ora lancia anche `test-platform.mjs`, che alla V1.3.3 non c'era. Non modifica `release/`.
- **`tests/test-platform.mjs`**: **un controllo in più** (da 27 a 28; i controlli dei calcoli da 332 a 333): un iPod touch di prima generazione, il cui user agent dice «iPod» e non «iPhone». Lo ha reso necessario una lacuna trovata dalle rotture di prova (vedi «Verifiche»). Non modifica l'app.
- **`tests/ui/ui_test_ios.py`**: **due controlli rafforzati** (restano 31): il popup deve coprire la barra delle schede anche per ordine di sovrapposizione (`z-index`), non solo perché l'app sotto è ferma. Lo ha reso necessario la rottura n. 10 di `mutate-ios.py`, che alla prima prova non veniva rilevata (vedi «Verifiche»). Non modifica l'app.
- **Documenti nuovi:** `RIPARTIRE_QUI.md` (per riprendere il lavoro in una nuova chat), `STORICO_VERSIONI.md` (tutte le versioni, con impronte e nomi vecchi e nuovi), `docs/verifiche/2026-12-05_V1.3.3-stabile.md` (esiti, ambiente e orari delle prove). **Aggiornati:** `README.md`, `PROJECT_STATE.md` (§0, §10 n. 34 e n. 36–37, §11 n. 31, §12, §13 n. 16, §14), `FILES.md` e questo registro.

### Non cambia (di proposito)
- **L'app, dentro, non è stata rinominata** (`PROJECT_STATE.md` §10, n. 36). Il telefono mostra ancora «Camper in Piano» (`<title>`, `<h1>`, piè di pagina e la sua voce inglese, `name` e `short_name` «In Piano» del manifest), il pulsante dice ancora «Ti piace Ciuchino Level?» («Like Ciuchino Level?» in inglese) e il menu «Condividi» ha ancora il titolo «Ciuchino Level». Cambiarli vuol dire cambiare l'app, cioè una **nuova versione** (V1.4); la lista di tutto ciò che andrebbe toccato è in `PROJECT_STATE.md` §13, n. 16.
- **I nomi interni**: `camper-in-piano.v1` (chiave del salvataggio), `camper-in-piano` (campo `app` della copia di sicurezza), `camper-in-piano-v1.3.3` (cache del service worker). Cambiarli farebbe perdere i dati salvati a chi usa già l'app.
- **`SHARE_URL`** (`https://tlprogames-blip.github.io/App_Livella_Pva_V2/`): è l'indirizzo del repository GitHub dell'utente; la rinomina del progetto non lo cambia.
- `release/`, `src/template.html`, `src/pwa/`, `src/assets/` (a parte il nome di un'immagine originale), `src/fonts/` e tutti gli altri test (a parte `tests/test-platform.mjs`, `tests/mutation-check.mjs`, `tests/ui/ui_test_ios.py` e `tests/ui/_paths.py`, sopra): stessi byte della V1.3.3 consegnata.

### Limiti e interpretazioni
1. **«Rinominiamo tutto il progetto» è stato letto come: il progetto, non l'app.** L'assistente non ha chiesto quale lettura intendesse l'utente (la scelta fatta non cambia nulla all'app e si può rifare). **È la prima cosa da confermare.** Se vuole il nome nuovo anche dentro l'app, è la V1.4: `PROJECT_STATE.md` §13, n. 16.
2. **L'indirizzo dell'app non cambia con questa rinomina e l'assistente non può cambiarlo.** Se l'utente rinominasse il repository su GitHub, l'indirizzo cambierebbe e quello vecchio smetterebbe, di norma, di aprirsi: servirebbe una nuova versione con `SHARE_URL` nuovo e chi ha installato l'app dovrebbe reinstallarla. I piani salvati stanno nel salvataggio del browser, legato al sito e non al percorso: **si pensa** che resterebbero, **non è stato provato**; la copia di sicurezza (Impostazioni) è la garanzia (`PROJECT_STATE.md` §10, n. 37).
3. **Restano simulazioni su un computer.** Né il popup per iPhone e iPad né il link PayPal sono stati provati dall'assistente su un telefono vero (il link lo ha provato l'utente): `PROJECT_STATE.md` §10, n. 32–33. «Stabile» vuol dire che **le prove automatiche passano tutte e che il file non si cambia più**, non che sia stato provato su ogni telefono.
4. **Nessun pacchetto nuovo per GitHub.** Lo ZIP piatto con i 7 file sarebbe identico, per contenuto, a quello già consegnato con la V1.3.3: non è stato rifatto. I 7 file sono anche dentro lo ZIP del progetto, in `release/`.
5. **Nulla è stato pubblicato né creato su GitHub o altrove** dall'assistente: i file sono stati consegnati solo come ZIP in questa conversazione.

### Verifiche
Tutte eseguite **sulla cartella di lavoro e poi su un'estrazione pulita dello ZIP** (una cartella nuova); comandi, ambiente, orari e righe originali in `docs/verifiche/2026-12-05_V1.3.3-stabile.md`.
- **Impronte e ricostruzione:** `node tools/verify-release.mjs` → 31 impronte su 31 uguali e file ufficiale = `release/index.html`; `node tools/build.mjs --check` → i 7 file ricostruiti dai sorgenti coincidono con `release/`; `python3 tools/make_icons.py` con l'immagine rinominata → le 5 immagini rigenerate coincidono, byte per byte, con quelle congelate (la copia provata era temporanea: `release/` non è stato toccato).
- `node tests/run-all.mjs` → **333 controlli** superati in 8 file.
- `node tests/mutation-check.mjs` → **38 rotture su 38 rilevate**; `python3 tests/ui/mutate-ios.py` → **20 su 20 rilevate**, ognuna dal controllo giusto (alla prima prova 19 su 20: vedi sotto).
- `python3 tests/ui/run-ui.py` → **1.636 controlli in 15 file** superati nella serie completa su estrazione pulita (la prima serie completa sulla V1.3.3: alla consegna era stato rilanciato solo `ui_test_ios.py`; sulla cartella di lavoro la serie è stata fatta in due tornate, vedi `docs/verifiche/`).
- **Un controllo di tempo è fallito una volta, e perché.** Nella prima serie sulla cartella di lavoro (2026-12-05 22:38:30) `ui_test_bray.py` ha dato 62 su 63: «tornato in piano, la conferma arriva dopo 4 secondi» ha misurato **3,931 s** contro un minimo ammesso di 3,95 s. In quel momento il computer stava facendo anche altro per me (comandi lanciati a mano mentre la serie girava); il valore viene da un controllo ogni 25 ms fatto dalla pagina, che col computer occupato ritarda e accorcia l'intervallo misurato. **L'app non è cambiata** (`BRAY_HOLD_MS` è 4000; i 27 controlli dei calcoli sul raglio passano e la rottura «raglio: attesa di 2 secondi invece di 4» è rilevata). Rilanciato **da solo, a computer libero, 2 volte su 2: passato 63 su 63** (prova 1: 63 su 63, 147 s; prova 2: 63 su 63, 147 s). E passato (63 su 63) anche nella serie completa sull'estrazione pulita dello ZIP. Il test **non è stato cambiato**. Resta un controllo sensibile al carico del computer (§10, n. 13): se fallisce di poco, va prima rilanciato da solo.
- **Una lacuna dei test, trovata dalle rotture di prova e chiusa.** La prima volta che è stato lanciato (2026-12-06, 00:19) `node tests/mutation-check.mjs` ha rilevato **37 rotture su 38**: non si accorgeva dell'errore «l'iPod non è più riconosciuto» (nel riconoscimento di `isAppleMobile` tolto il nome «iPod»). Il motivo: l'unico iPod nella tabella di `tests/test-platform.mjs` ha nell'user agent anche «iPhone OS» e passava lo stesso; l'iPod touch della prima generazione, invece, dice solo «iPod» e non «iPhone», e un errore così sarebbe passato inosservato. È stato aggiunto **un controllo** (un iPod touch di prima generazione: `test-platform.mjs` da 27 a 28 controlli, il totale dei calcoli da 332 a 333) e le rotture sono state rifatte: **38 su 38**. **L'app non è cambiata**: `isAppleMobile` riconosceva già quell'iPod (il controllo nuovo passa sulla V1.3.3 così com'è e fallisce solo se si rompe il riconoscimento). Le righe della prima prova sono riportate in `docs/verifiche/2026-12-05_V1.3.3-stabile.md`, §3.2.
- **Una seconda lacuna, nel test del popup nel browser, trovata e chiusa.** La prima volta che sono state lanciate (2026-12-06, 00:20) le rotture del popup (`python3 tests/ui/mutate-ios.py`) ne hanno rilevate **19 su 20**: la numero 10, «il popup finisce dietro la barra delle schede (z-index 1 invece di 60)», faceva passare tutti i 31 controlli di `ui_test_ios.py`. Il motivo: il test controllava solo che il tocco sulle schede finisse sul popup, ma l'app sotto è già «ferma» (`inert`) e non riceve tocchi comunque; un popup finito dietro la barra, con la barra ben in vista (non velata) sopra di lui, non si vedeva. **Nell'app, com'è, il popup sta sopra** (`z-index` 60 contro 5 della barra): la lacuna era del test. Sono stati **rafforzati due controlli esistenti** («non ci si arriva…» sull'iPhone e «iPad: tutte e tre le schede sono coperte…»): ora tolgono per un istante `inert` e verificano che il popup copra la barra anche per ordine di sovrapposizione (`NOINERT` in `tests/ui/ui_test_ios.py`). Il numero dei controlli non cambia (31). Rifatte tutte le rotture: **20 su 20**. Il test rafforzato è stato rilanciato da solo (31 su 31) e poi nella serie completa sull'estrazione pulita dello ZIP. Nella prima passata la serie nel browser (`ui_test_ios.py` compreso) aveva provato la versione di prima del test: stesso numero di controlli.
- **Correzione di un numero della V1.3.3:** i documenti consegnati dicevano che `ui_test_ios.py` ha **32** controlli e che la serie completa ne ha **1.637** (1.605 + 32). I controlli sono **31** e il totale è **1.636** (1.605 + 31). Con ogni probabilità il «32» contava anche la riga finale «TUTTO OK»: nell'uscita del test le righe che **contengono** «OK» sono 32, quelle che **cominciano** con «OK» (i controlli) 31.
- **Sintassi** di tutti i file Node (`node --check`) e Python (`ast.parse`) del progetto. **Cartelle e ZIP delle versioni precedenti** (V1.0 … V1.3.3, 19 voci): nessuna è cambiata. Per la V1.0–V1.3.2 il confronto è con le impronte registrate prima del lavoro; per la V1.3.3 con quelle registrate a lavoro avviato (non ce n'era una anteriore), con il sostegno della data dei file: nessuno è più recente della richiesta (`docs/verifiche/`, §8).
- **Limite:** sono simulazioni su un computer (`PROJECT_STATE.md` §10, n. 32–33 e n. 36–37).

---

## [1.3.3] — 2026-12-05 — Nuovo link PayPal e popup dell'asino su iPhone e iPad

**Richiesta (2026-12-05, 21:48):** «Sostituiamo il link Paypal con questo: https://www.paypal.com/donate/?business=8PCTA32YYWJXU&no_recurring=0&item_name=Grazie+mille+-+Thank+you+so+much+-+Muito+obrigado+-+Merci+beacoup+-+Vielen+Dank%21&currency_code=EUR    non fare altri test (sarebbero inutili e lenti)compila solamente sostituendo il link, l'ho già provato io. Aggiungiamo un popup all' avvio se identifichiamo che il telefono che ha aperto l'app è iphone o ipad. ti allego immagine da usare, quando tocchi l'asino si sente il raglio.. Se appare l'asino non facciamo utilizzare l'app (app rimane in sottofondo, si vede ma non ci si può arrivare su iphone).» (con l'immagine «Ciuchino_sceglie_Android.png»)
Due modifiche all'app: il link di «Dona con PayPal» è cambiato e su iPhone e iPad compare il popup dell'asino. Il resto non è stato toccato.

**File ufficiale:** `CiuchinoLevel_V1.3.3.html` — 560.461 byte — SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`. È identico, byte per byte, a `release/index.html`.
La V1.0, la V1.1, la V1.2, la V1.3, la V1.3.1 e la V1.3.2 ufficiali restano **intatte** in `archivio/` (SHA-256 nel file `SHA256SUMS.txt`; la V1.3.2 è `archivio/CiuchinoLevel_V1.3.2.html`, 402.771 byte, `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232`).
Rispetto alla V1.3.2 **cambiano solo `index.html` e `sw.js`**: manifest e icone sono identici.

### Cambia nell'app
- **Il link di «Dona con PayPal»** (`#donateBtn`, nell'HTML) è quello nuovo, copiato lettera per lettera dal messaggio dell'utente. Finisce con `currency_code=EUR`:
  `https://www.paypal.com/donate/?business=8PCTA32YYWJXU&no_recurring=0&item_name=Grazie+mille+-+Thank+you+so+much+-+Muito+obrigado+-+Merci+beacoup+-+Vielen+Dank%21&currency_code=EUR`
  Il titolo della donazione (`item_name`) è ora «Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!» (italiano, inglese, portoghese, francese, tedesco). «**beacoup**» è scritto come nel link dato (in francese si scrive «beaucoup»): **non è stato corretto**, perché è dentro il link. Nell'HTML il link è scritto con «&amp;» al posto di «&».
- **Il popup dell'asino su iPhone e iPad.** All'avvio l'app guarda che telefono l'ha aperta (`isAppleMobile`, nuovo blocco `PLATFORM`): se è un **iPhone, un iPod touch o un iPad** compare, a tutto schermo, l'immagine dell'asino con gli occhiali da sole («Sorry, I only work with Android!»).
  - **Come riconosce iPhone e iPad:** l'user agent contiene `iPhone`, `iPad` o `iPod`; oppure — l'iPad con iPadOS 13 o più recente si presenta come un Mac («Macintosh», `MacIntel`) — è un «Mac» con **più di un punto di contatto** (`maxTouchPoints > 1`), perché un Mac vero non ha lo schermo a tocco. Un user agent con «Android» non è **mai** un iPhone, qualunque altra parola contenga.
  - **Che cosa fa il popup:** copre tutto lo schermo con un velo scuro (60 %) e una lieve sfocatura; sotto l'app si vede ma è ferma: `#app` è `inert` (non riceve tocchi, tastiera né lettore di schermo) e `aria-hidden`. Non c'è un pulsante per chiuderlo, né Esc, né tocco fuori; Tab resta sull'asino. Compare a ogni apertura dell'app e non si salva niente.
  - **Il raglio:** toccando l'asino (o con Invio e Spazio) si sente il raglio, lo stesso di «Ascolta il raglio» in Impostazioni, e l'asino fa un piccolo saltello (non richiesto; solo se il telefono non ha «riduci movimento»). Prima del suono l'app chiede a Safari di trattarlo come riproduzione (`navigator.audioSession.type = 'playback'`, da Safari 16.4), perché si senta anche con l'interruttore del silenzioso: **non provato**.
  - **L'immagine** sta dentro il file ma è decodificata **solo quando il popup compare**: su Android non costa nulla in memoria. È l'originale dell'utente ridotta (da 1243×1265 e 2,5 MB a 720×733 e 114.820 byte, WebP con trasparenza; `tools/make_donkey.py`); l'originale è conservata in `src/assets/originali/ciuchino-sceglie-android-originale.png`. Il file dell'app passa da 402.771 a 560.461 byte.
  - **Anteprima su Android o sul computer** (extra non richiesto, per poter vedere il popup senza un iPhone): aprire l'app con **`#iphone`** in fondo all'indirizzo. Si toglie con una riga in `init()`.
- **Inglese:** una voce nuova nel dizionario `EN` (il nome del pulsante dell'asino per i lettori di schermo): 377 voci in tutto, erano 376. Le parole scritte nell'immagine non si traducono: sono pixel, in inglese per tutti.
- **Etichette di versione:** il piè di pagina dice «versione 1.3.3» (e «version 1.3.3» in inglese), la cache del service worker si chiama `camper-in-piano-v1.3.3`, `package.json` dice 1.3.3.

### Non cambia (di proposito)
- Il resto dell'app: calcolo dei consigli, neon, sensori, le due domande della V1.3, la tolleranza predefinita 0,7°, lingua, installazione, le due scelte «Dona con PayPal» e «Dillo ad un amico!» (a parte il link). I blocchi puri `CORE`, `PARSERS`, `BRAY`, `PWA` e `SETTINGS` sono identici, byte per byte, a quelli della V1.3.2; il blocco `I18N` cambia solo per il piè di pagina e per la voce nuova; **nasce** il blocco `PLATFORM`. `const IOS` (il segno dei sensori e il permesso del movimento su iOS) non è stato toccato.
- **Nessun codice di aggiornamento** (§11, n. 28 di `PROJECT_STATE.md`).
- Rispetto alla V1.3.2 le **sole righe esistenti modificate** sono: l'`href` di `#donateBtn`, il piè di pagina (HTML) e la sua voce inglese, il nome della cache in `sw.js` e la versione in `package.json`. Tutto il resto è **aggiunto**: 14 righe di stile (il popup), 3 righe di HTML, 2 righe nel dizionario inglese (commento e voce), il blocco `PLATFORM` (11 righe), la funzione `showIosGate` con la sua costante (23 righe) e una riga in `init()`.

### Limiti e interpretazioni (si cambiano con una riga)
1. **Il popup non è mai stato visto su un iPhone o un iPad veri.** Le prove sono fatte con Chromium del computer che **si finge** un iPhone (390×664, 320×568 e in orizzontale 844×390) e un iPad (user agent vecchio e «Mac con schermo a tocco»), più un Pixel, un Mac e un Windows finti. **Non si sa**: come Safari mostri il popup (barra degli indirizzi che cambia l'altezza, tacca, bordi sicuri); se il raglio si senta davvero, e con l'interruttore del silenzioso; se sulle versioni di Safari più vecchie l'app resti ferma (il velo la copre comunque, ma `inert` può mancare); come si comporti nell'app aggiunta alla schermata Home. Il riconoscimento dell'iPad che si presenta come Mac è **un'euristica**: un Mac con più di un punto di contatto verrebbe fermato, e un iPad con un user agent diverso da quelli noti no. Prova sul telefono: `PROJECT_STATE.md` §10.1, n. 11.
2. **Il nuovo link PayPal non è stato provato.** L'utente ha chiesto di non fare altri test («sarebbero inutili e lenti») e ha detto di aver già provato il link. Ho solo controllato, senza browser né rete, che nel codice sia uguale, lettera per lettera, a quello del suo messaggio e che il vecchio titolo non sia rimasto. **PayPal non è stato contattato** e `ui_test_support.py` non è stato rilanciato (nel file ho cambiato soltanto il link atteso e il titolo atteso).
3. **Le prove lunghe non sono state rifatte alla consegna** (stessa richiesta; **rifatte tutte alla chiusura stabile**, voce «1.3.3 stabile»): vedi «Verifiche». Ho letto la richiesta così: nessuna prova per il link; per il popup solo controlli veloci (circa un minuto in tutto), perché un errore nel riconoscimento chiuderebbe l'app a chi usa Android. Il rischio che resta è che un test vecchio contenga un'attesa che il popup o il nuovo link rendono falsa; per questo ho cercato nei test del browser qualunque uso di un user agent iPhone, iPad o Mac (non ce n'è: nessuno dei vecchi test dovrebbe essere fermato dal popup), ma «non dovrebbe» non è «provato».
4. **Interpretazioni.** (a) «iphone o ipad» → iPhone, iPod touch e iPad, anche quando l'iPad si presenta come un Mac; Android mai. (b) «non facciamo utilizzare l'app (app rimane in sottofondo, si vede ma non ci si può arrivare)» → l'app si vede **scurita e un po' sfocata** (velo al 60 % e 2 px di sfocatura: scelta mia, si cambia in `.iosgate`), ferma e coperta; il popup **non si chiude**, a ogni apertura ricompare. (c) «quando tocchi l'asino si sente il raglio» → ogni tocco fa partire il raglio intero (circa 4 secondi, lo stesso file). (d) L'immagine è ridotta a 720 px di larghezza (vedi sopra). (e) `#iphone` e il saltello dell'asino sono extra non richiesti. (f) La versione è **1.3.3** e non 1.4. (g) Nell'immagine «whit» sta per «with» e «i only» ha la «i» minuscola; nel link «beacoup» sta per «beaucoup»: **non li ho corretti**, né l'immagine né il link sono miei.
5. **Chi usa un iPhone non può più usare l'app**, nemmeno ciò che funzionerebbe (simulazione, piani, copia di sicurezza). Chi ci ha già salvato dei piani li ha ancora nel telefono (`localStorage`) ma non li può né vedere né esportare finché apre l'app da lì.
6. **Non è una protezione**: si basa sull'user agent, che chiunque può cambiare. Serve a dire a chi ha un iPhone che l'app non è per lui, non a impedirglielo.

### Verifiche
- **Eseguite sulla V1.3.3:** `node tests/run-all.mjs` → **332 controlli** superati (erano 305; **nuovo** `tests/test-platform.mjs`, 27 controlli: Pixel, Samsung, tablet Android e un Android con «iPhone» nell'user agent mai fermati; iPhone con Safari, Chrome e Firefox, iPod, iPad vecchio, iPad moderno come Mac con tocco e iPhone con «sito desktop» sempre fermati; Mac, Windows e Linux senza tocco mai fermati; dati mancanti; l'immagine incorporata è un WebP 720×733 con trasparenza e pesa fra 60 e 200 KB; la chiamata in `init()` c'è una volta sola; il popup è nascosto nell'HTML e ha un solo pulsante).
- `python3 tests/ui/ui_test_ios.py` → **31 controlli** superati (alla consegna era scritto «32»: correzione della chiusura stabile, voce «1.3.3 stabile»), circa 20 secondi (**nuovo**, registrato in `run-ui.py`): Pixel finto → nessun popup, nessuna immagine caricata, le schede si usano; Mac e Windows → nessun popup; iPhone finto → l'immagine si carica, sta tutta nello schermo e al centro, il velo è semitrasparente, l'app è `inert` e `aria-hidden`, la barra delle schede e il disegno sono coperti, i tocchi sulle schede non fanno niente, Esc, Tab e il tocco sullo sfondo non lo chiudono, un tocco sull'asino fa il raglio (4,075 s), un secondo tocco e Invio ne fanno altri, nessun errore in console, ricaricando ricompare, niente salvato; iPhone in orizzontale e a 320 px → sta nello schermo; nome del pulsante in italiano e in inglese; iPad come Mac con tocco e iPad vecchio; `#iphone` su Android lo mostra e il raglio funziona, `#altro` non fa niente.
- `node tools/build.mjs --check`: i 7 file ricostruiti coincidono con `release/`. `node tools/verify-release.mjs`: tutte le impronte coincidono (31 file). Controllo statico del link: nell'HTML e nella costante del test è uguale a quello del messaggio. Controllo della sintassi di tutti i file Python di `tests/` e `tools/`.
- **Cambiati a mano e NON rilanciati alla consegna (rilanciati alla chiusura stabile, voce «1.3.3 stabile»):** `tests/ui/ui_test_support.py` (link e titolo attesi, «1.3.3» nel piè di pagina), `tests/ui/_paths.py`, `pwa_test.py`, `ui_test_install.py`, `ui_test_v7.py` e `tools/verify-release.mjs` (nomi di versione, di cache e del file ufficiale), `tests/ui/run-ui.py` e `tests/run-all.mjs` (registrano i due test nuovi).
- **Non rieseguiti alla consegna** (richiesta dell'utente; **poi rifatti tutti alla chiusura stabile**, voce «1.3.3 stabile»): i **1.605 controlli nel browser** dei 14 file della V1.3.2 (circa 18 minuti; con il test nuovo il totale previsto era scritto 1.637 in 15 file; è **1.636** in 15 file, voce «1.3.3 stabile»), `node tests/mutation-check.mjs` (26 rotture), le 30 rotture a mano della V1.3.2 e la prova «in una cartella pulita» dell'intera serie. Lo stato di queste prove resta quello della V1.3.2 (CHANGELOG, voce 1.3.2).
- Schermata nuova: `docs/screenshots/14-popup-asino-iphone.png` (un Chromium che si finge iPhone: l'asino al centro, l'app scurita e sfocata sotto).
- **Limite:** sono simulazioni su un computer; né il popup né il nuovo link sono stati provati su un telefono (`PROJECT_STATE.md` §10, n. 32–35).

---


## [1.3.2] — 2026-12-05 — «Ti piace Ciuchino Level?»: due scelte, Dona con PayPal e Dillo ad un amico!

**Richiesta (2026-12-05, 20:27):** «Si è aggiornata. Avevo l app installata sul telefono l ho dovuta chiudere. Non è un problema, ci sta che l'aggiornamento dei sistemi sia anche ritardato di diverso tempo, questo non mi interessa e va benissimo così. Aggiungiamo ora alla nuova versione la scelta tra donazione e invia link. alla pressione del tasto TI PIACE CIUCHINO LEVEL si apre a sinistra il tasto dona di paypal {https://www.paypal.com/donate/?business=8PCTA32YYWJXU&no_recurring=0&item_name=Thank+you+for+your+%0AGrazie+per+la+tua+donazione%2C+mi+permette+di+sviluppare+Ciuchino+Level+e+altre+applicazioni+utili+%F0%9F%98%8D&currency_code=EUR) oppure a destra DILLO AD UN AMICO! e inviamo il link»
**Esito della prova della 1.3.1 (riferito dall'utente):** l'app installata sul telefono **si è aggiornata**; per vederlo ha dovuto **chiuderla** (e riaprirla). Dopo quanto tempo e dopo quante aperture non è stato misurato, e all'utente non interessa («ci sta che l'aggiornamento dei sistemi sia anche ritardato di diverso tempo»). Coincide con la previsione scritta nella 1.3.1: un'app che non viene chiusa del tutto non controlla niente.
Una sola modifica all'app: il pulsante della 1.3.1 diventa «Ti piace Ciuchino Level?» e apre due scelte.

**File ufficiale:** `CiuchinoLevel_V1.3.2.html` — 402.771 byte — SHA-256 `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232`. È identico, byte per byte, a `release/index.html`.
La V1.0, la V1.1, la V1.2, la V1.3 e la V1.3.1 ufficiali restano **intatte** in `archivio/` (SHA-256 nel file `SHA256SUMS.txt`; la V1.3.1 è `archivio/CiuchinoLevel_V1.3.1.html`, 401.151 byte, `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6`).

### Cambia nell'app
- **Il pulsante in fondo a Impostazioni** (subito sopra la riga della versione, sotto «Ripristina impostazioni predefinite») ora si chiama **«Ti piace Ciuchino Level?»** (a schermo, come tutti i pulsanti, in maiuscolo: TI PIACE CIUCHINO LEVEL?). Un tocco **apre**, sotto il pulsante, una riga con **due scelte affiancate**, della stessa larghezza; un altro tocco la richiude. All'avvio sono chiuse: aperto o chiuso non si salva.
  - **A sinistra «Dona con PayPal»** (DONA CON PAYPAL): un collegamento che apre **in un'altra scheda** la pagina di donazione PayPal dell'utente. Il link è nell'HTML (`#donateBtn`); vedi sotto.
  - **A destra «Dillo ad un amico!»** (DILLO AD UN AMICO!): fa **esattamente quello che faceva il pulsante della 1.3.1** (stessa funzione `shareApp`, stesso `SHARE_URL`): apre il menu «Condividi» di Android con il titolo «Ciuchino Level» e il link `https://tlprogames-blip.github.io/App_Livella_Pva_V2/`; se il browser non ha il menu copia il link e dice «Link copiato.»; se nemmeno la copia funziona lo scrive a schermo.
- Le due scelte restano aperte anche dopo aver toccato una delle due. Aprendo o richiudendo, il messaggio di «Dillo ad un amico!» («Link copiato.» o «Copia questo link: …») sparisce. L'apertura fa scorrere la pagina il minimo necessario perché la riga non finisca sotto la barra delle schede (`scrollIntoView`, con un margine sotto la riga).
- Sui telefoni stretti (320 px) i testi dei due pulsanti vanno a capo su due righe bilanciate (`text-wrap: balance`).
- Accessibilità: il pulsante dichiara quale riga controlla (`aria-controls`) e se è aperta (`aria-expanded`); chiuse, le scelte non si raggiungono con Tab.
- **Inglese:** LIKE CIUCHINO LEVEL? · DONATE WITH PAYPAL · TELL A FRIEND! (nel dizionario `EN`: tre voci nuove, e la voce del vecchio pulsante tolta perché non serve più: 376 voci in tutto, erano 374). «Link copiato.» e «Copia questo link:» restano.
- **Etichette di versione:** il piè di pagina dice «versione 1.3.2» (e «version 1.3.2» in inglese), la cache del service worker si chiama `camper-in-piano-v1.3.2`, `package.json` dice 1.3.2.

### Il link PayPal
- È **quello scritto dall'utente**, lettera per lettera, tranne due segni che erano del messaggio e non del link: la «{» davanti e la «)» in fondo (con la «)» il codice valuta sarebbe diventato «EUR)»). Finisce con `currency_code=EUR`:
  `https://www.paypal.com/donate/?business=8PCTA32YYWJXU&no_recurring=0&item_name=Thank+you+for+your+%0AGrazie+per+la+tua+donazione%2C+mi+permette+di+sviluppare+Ciuchino+Level+e+altre+applicazioni+utili+%F0%9F%98%8D&currency_code=EUR`
- Il titolo della donazione (`item_name`) è preso **così com'è**: «Thank you for your», a capo, «Grazie per la tua donazione, mi permette di sviluppare Ciuchino Level e altre applicazioni utili 😍». Quel «Thank you for your» resta a metà frase (sembra un resto del testo predefinito di PayPal): **non è stato cambiato**, non era stato chiesto. Per sistemarlo si modifica la pagina del pulsante di donazione su PayPal e si dà il nuovo link (`PROJECT_STATE.md` §13, n. 14).
- Nell'HTML il link è scritto con «&amp;» al posto di «&» (così si scrive nell'HTML; il browser lo legge come «&»).
- Il collegamento ha `target="_blank"` e `rel="noopener noreferrer"`: si apre in un'altra scheda, che non ha accesso all'app e non riceve da quale pagina si arriva.

### Non cambia (di proposito)
- Il resto dell'app: calcolo dei consigli, neon, sensori, le due domande della V1.3, tolleranza predefinita 0,7°, lingua, installazione, «Ripristina impostazioni predefinite». I blocchi puri `CORE`, `PARSERS`, `BRAY`, `PWA` e `SETTINGS` sono identici, byte per byte, a quelli della V1.3.1; il blocco `I18N` cambia solo per il piè di pagina e per le voci dei pulsanti. `shareApp`, `SHARE_URL` e il messaggio di ripiego sono quelli della 1.3.1.
- **Nessun codice di aggiornamento**: l'aggiornamento resta quello di prima (service worker «stale-while-revalidate», `skipWaiting`, `clients.claim`), con il solo nome della cache cambiato.
- `manifest.webmanifest` e le quattro icone sono identici a quelli della V1.3.1: **per aggiornare l'app cambiano solo `index.html` e `sw.js`** (ricaricare gli altri cinque non fa danni).
- Rispetto alla V1.3.1 le **sole righe esistenti modificate** sono: il vecchio pulsante (HTML: cambia il testo e passa dentro la riga delle scelte; resta `#shareBtn`), la riga di stile `#shareBtn{text-wrap:balance}` (ora vale per i tre pulsanti), il piè di pagina (HTML) e la sua voce inglese, la voce inglese del vecchio pulsante con il suo titoletto (sostituiti da quelli nuovi), il nome della cache in `sw.js` e la versione in `package.json`. Tutto il resto è **aggiunto**: due righe di stile, il pulsante «Ti piace Ciuchino Level?», la riga delle scelte e il collegamento «Dona con PayPal» (HTML), la funzione `toggleSupport`, una riga per il tocco in `init()`.

### Limiti e interpretazioni (si cambiano con una riga)
1. **Il collegamento PayPal è provato solo con una pagina finta.** Si è controllato che l'app apra una scheda nuova con l'indirizzo giusto, lettera per lettera, e che quella scheda non abbia accesso all'app; la richiesta a PayPal è intercettata e sostituita: **PayPal non è stato contattato**. **Non** si sa come la pagina si presenti a chi dona (titolo, importo, il testo «Thank you for your…»), come Android la apra nell'app installata (scheda interna di Chrome, app PayPal se è installata, browser predefinito), né se la donazione arrivi all'utente. Va provato sul telefono (`PROJECT_STATE.md` §10.1, n. 10). Senza rete la pagina non si apre: è un sito esterno.
2. **Interpretazioni.** (a) «TI PIACE CIUCHINO LEVEL» → scritto **con il punto interrogativo**, «Ti piace Ciuchino Level?»: nel messaggio non c'era, ma è una domanda; si toglie con una riga (HTML e voce `EN`). (b) «si apre a sinistra … oppure a destra …» → le due scelte compaiono **sotto** il pulsante, affiancate, e **restano** finché non si tocca di nuovo il pulsante; non lo sostituiscono. (c) «il tasto dona di paypal» → un pulsante di testo, «Dona con PayPal», con lo stile degli altri; **non** il pulsante giallo ufficiale di PayPal con il suo logo (servirebbe un'immagine di PayPal, e non è stato chiesto). (d) «inviamo il link» → il link dell'app, come nella 1.3.1, e non quello della donazione. (e) La versione è **1.3.2** e non 1.4: è una modifica piccola alla stessa funzione; il nome si cambia con una riga.
3. **Il messaggio del ripiego non si cancella cambiando lingua** (come nella 1.3.1: `applyLang` non è stato toccato); sparisce al tocco successivo di «Dillo ad un amico!» e, da questa versione, aprendo o richiudendo le scelte. Compare solo senza menu «Condividi» o se Android lo rifiuta.
4. Il link della condivisione è fisso nel codice (`SHARE_URL`) e quello PayPal nell'HTML (`#donateBtn`): se uno dei due indirizzi cambia serve una nuova versione.
5. «Dona con PayPal» non salva né cambia niente nell'app: nella prova la scheda dell'app resta com'era, con le due scelte ancora aperte. Che cosa veda l'utente tornando dalla pagina PayPal sul telefono (tasto «indietro», cambio di app) non è stato provato (`PROJECT_STATE.md` §10.1, n. 10).

### Verifiche
- `node tests/run-all.mjs`: **305 controlli** superati (invariati). `node tests/mutation-check.mjs`: **26 su 26** modifiche rilevate. `node tools/build.mjs --check`: i 7 file ricostruiti coincidono con `release/`. `node tools/verify-release.mjs`: tutte le impronte coincidono.
- `python3 tests/ui/run-ui.py`: **1.605 controlli** nel browser in 14 file (erano 1.461 in 13). **Nuovo:** `tests/ui/ui_test_support.py` (**146** controlli): posto del pulsante (la scheda Impostazioni ha solo tre elementi in più della V1.3); stato di partenza (scelte chiuse, nascoste, senza spazio, fuori dalla tastiera, nessuna richiesta verso l'esterno); apertura e richiusura (`aria-expanded`, cinque e sei tocchi, niente salvato, la riga si vede sopra la barra delle schede, la pagina scorre da sola se il pulsante è appena sopra la barra); Dona a sinistra e Dillo ad un amico! a destra, stessa larghezza e altezza, spazi di 10 e 14 px; il messaggio che sparisce; la tastiera; il link PayPal lettera per lettera e a pezzi (indirizzo, beneficiario, valuta, titolo con l'emoji, nessuna «)» in fondo), `target` e `rel`; un tocco su «Dona» apre una scheda nuova con quell'indirizzo, che è l'unica richiesta verso l'esterno, senza accesso all'app, e l'app resta com'era; «Dillo ad un amico!» non apre schede; inglese e cambio di lingua con le scelte aperte; 320, 360 e 412 px, chiaro e scuro, italiano e inglese (nessun testo tagliato, contrasto ≥ 4,5:1, mai oltre due righe); telefono in orizzontale; «Ripristina» che funziona come prima.
  `tests/ui/ui_test_share.py` (100 controlli, erano 102) è stato adattato: la condivisione è la stessa, ma si apre prima la riga delle scelte; i controlli sul posto del pulsante sono passati al file nuovo.
- Prova di rottura fatta **a mano** su copie temporanee (lo script non fa parte del pacchetto; `release/` non è stato toccato): **30 rotture su 30 fanno fallire il test giusto**, ognuna per il motivo atteso: nove sulla condivisione (link sbagliato di una lettera, senza la barra finale, con http, menu chiuso trattato come errore, tocco non collegato, messaggio sbagliato, dato in più inviato, messaggio vuoto che occupa spazio, senza la copia di ripiego) e ventuno sulle scelte e su PayPal (una lettera diversa nel beneficiario, la «)» in fondo, `no_recurring` o valuta cambiati, senza `target` o senza `rel`, scelte non chiuse all'avvio, pulsante non collegato o che non cambia mai stato, `aria-expanded` o `aria-controls` sbagliati, ordine invertito, una colonna sola, spazio sbagliato, messaggio che non sparisce, senza scorrimento o con troppo scorrimento, testi sbagliati in italiano e in inglese, piè di pagina vecchio, «Dona» che attiva anche la condivisione). Una all'inizio **non** veniva rilevata («senza scorrimento»): il test partiva sempre dal fondo della pagina, dove la riga si vede anche senza scorrere. Ho aggiunto la prova che mancava (il pulsante appena sopra la barra delle schede: 16 controlli in più, da 130 a 146) e la rottura è stata rilevata; ho aggiunto anche «scorre troppo». Le altre 28 le avevo provate col test di prima: con quell'aggiunta il test ha solo più controlli, non meno.
- Negli altri test esistenti cambiano solo i nomi di versione: `pwa_test.py` (cache `camper-in-piano-v1.3.2`), `ui_test_install.py` e `ui_test_v7.py` (piè di pagina «versione 1.3.2»), `_paths.py` e `tools/verify-release.mjs` (file ufficiale), `run-ui.py` (registra il test nuovo e descrive quello adattato), `run-all.mjs` (un commento). Schermata nuova: `docs/screenshots/13-scelte-dona-e-condividi.png` (la `12-pulsante-condividi.png` resta: mostra il pulsante della V1.3.1).
- **Limite:** sono simulazioni su un computer; né «Dona con PayPal» né «Dillo ad un amico!» sono stati provati sul telefono (`PROJECT_STATE.md` §10, n. 27, 29–31).

---


## [1.3.1] — 2026-12-05 — Pulsante «Ti piace Ciuchino? Dillo ad un amico!» (versione di prova per l'aggiornamento)

**Richiesta (2026-12-05, 19:21):** «Ok facciamo una prova. Creiamo la prossima versione chiamandola 1.3.1 e aggiungiamo nelle impostazioni il tasto condividi che deve inviare il link https://tlprogames-blip.github.io/App_Livella_Pva_V2/ premendo sul pulsante TI PIACE CIUCHINO? DILLO AD UN AMICO!
poi io caricherò questo aggiornamento e ti farò sapere se aprendo l'app installata sul mio Android dopo un po' di tempo e dopo qualche riapertura, la vedrò aggiornarsi. Aggiungiamo solo il pulsante sopra la versione 1.3.1 in fondo come ora in impostazioni. Non toccare null'altro nel codice, anche se pensi che potrebbe non funzionare... Così facciamo una prova»
Una sola modifica all'app: il pulsante. Lo scopo della versione è una **prova**: vedere se un'app già installata si aggiorna da sola con il meccanismo che c'era già (nessun codice di aggiornamento è stato aggiunto).

**File ufficiale:** `CiuchinoLevel_V1.3.1.html` — 401.151 byte — SHA-256 `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6`. È identico, byte per byte, a `release/index.html`.
La V1.0, la V1.1, la V1.2 e la V1.3 ufficiali restano **intatte** in `archivio/` (SHA-256 nel file `SHA256SUMS.txt`; la V1.3 è `archivio/CiuchinoLevel_V1.3.html`, 399.937 byte, `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964`).

### Aggiunto nell'app
- **Pulsante «Ti piace Ciuchino? Dillo ad un amico!»** (a schermo, come tutti i pulsanti, in maiuscolo: TI PIACE CIUCHINO? DILLO AD UN AMICO!) in fondo a Impostazioni, **subito sopra la riga «Camper in Piano · versione 1.3.1 · …»** e sotto «Ripristina impostazioni predefinite». Stile pieno come gli altri pulsanti principali; sui telefoni stretti va a capo in due righe bilanciate (`text-wrap: balance`).
  Un tocco apre il **menu «Condividi» di Android** (`navigator.share`) con il titolo «Ciuchino Level» e il link `https://tlprogames-blip.github.io/App_Livella_Pva_V2/` (scritto nel codice: costante `SHARE_URL`; non si manda nient'altro). Se si chiude il menu senza scegliere niente, non succede niente.
  Se il browser non ha il menu (o lo rifiuta, o è già aperto), il link va negli appunti e sotto il pulsante compare «**Link copiato.**»; se nemmeno la copia funziona, compare «**Copia questo link:** https://…» da copiare a mano. Il messaggio sparisce al tocco successivo. Il pulsante non cambia e non salva niente.
- **Inglese:** tre voci in più nel dizionario `EN` (374 in tutto, erano 371): «Like Ciuchino? Tell a friend!» (a schermo LIKE CIUCHINO? TELL A FRIEND!), «Link copied.» e «Copy this link:». Il piè di pagina («version 1.3.1») è la voce di prima con la versione nuova.
- **Etichette di versione:** il piè di pagina dice «versione 1.3.1»; la cache del service worker si chiama `camper-in-piano-v1.3.1` (la V1.3: `camper-in-piano-v1.3`); `package.json` dice 1.3.1.

### Non cambia (di proposito: «Non toccare null'altro nel codice»)
- Tutto il resto dell'app: calcolo dei consigli, neon, sensori, le due domande della V1.3, la tolleranza predefinita 0,7°, lingua, installazione. I blocchi puri `CORE`, `PARSERS`, `BRAY`, `PWA` e `SETTINGS` sono identici, byte per byte, a quelli della V1.3 (controllato); il blocco `I18N` ha solo le voci in più e il piè di pagina.
- Rispetto alla V1.3 le **sole righe esistenti modificate** sono: il piè di pagina (HTML) e la sua voce inglese, il nome della cache in `src/pwa/sw.js` e la versione in `package.json`. Tutto il resto è **aggiunto** (tre righe di stile, due elementi HTML, la funzione `shareApp` con `SHARE_URL`, una riga per il tocco in `init()`, tre voci inglesi). Il resto del codice, compreso l'elenco dei messaggi che `applyLang` azzera, non è stato toccato.
- `manifest.webmanifest` e le quattro icone sono identici a quelli della V1.3: **per aggiornare l'app cambiano solo `index.html` e `sw.js`** (ricaricare gli altri cinque non fa danni).
- Nessun codice di aggiornamento: né avvisi «versione nuova», né `registration.update()`, né altro. Il service worker è quello della V1.3 (stale-while-revalidate, `skipWaiting`, `clients.claim`), con il solo nome della cache cambiato.

### La prova dell'aggiornamento: che cosa ci si aspetta (previsione, NON ancora verificata sul telefono)
Previsione ricavata dal codice e dalla documentazione di Chrome, dei service worker e di GitHub Pages:
1. Dopo aver caricato i file, GitHub Pages impiega fino a una decina di minuti per pubblicarli; poi, per **fino a 10 minuti** (`Cache-Control: max-age=600`, non modificabile da chi pubblica), il browser può ancora ricevere i file vecchi.
2. Ogni apertura **a freddo** dell'app installata (non solo rimessa in primo piano) fa controllare `sw.js` a Chrome, che lo confronta saltando la cache HTTP. Se è cambiato, il nuovo service worker si installa, scarica i file nuovi e cancella la cache vecchia.
   **La prima apertura con rete dopo la pubblicazione mostra ancora la versione vecchia** (la pagina viene servita dalla memoria mentre quella nuova si scarica); **l'apertura successiva mostra la 1.3.1**.
3. Un'app mai chiusa del tutto (solo rimessa in primo piano) non fa nessuna navigazione e quindi non controlla niente: va chiusa e riaperta.
4. Si riconosce dal piè di pagina in fondo a Impostazioni («versione 1.3.1») e dal pulsante nuovo.
Da annotare nella prova: l'ora in cui i file sono stati caricati; a ogni apertura l'ora, se c'era rete e quale versione si vede. Se dopo diverse aperture a freddo, con rete e a oltre 20–30 minuti dalla pubblicazione, si vede ancora la 1.3, il limite sta nel meccanismo (cache di GitHub Pages, WebAPK, memoria del browser) e non nel pulsante: il passo dopo è un nuovo studio, non una correzione di questa versione.

### Limiti e interpretazioni (si cambiano con una riga)
1. **Il pulsante è provato solo con un menu «Condividi» e degli appunti finti** (Chrome del computer). Si è controllato che l'app chieda il menu con il link giusto, lettera per lettera, e che i ripieghi funzionino; **non** che WhatsApp o un'altra app lo riceva, né come lo mostri Android, né come si comporti il menu dentro l'app installata (WebAPK). Va provato sul telefono (`PROJECT_STATE.md` §10.1, n. 9).
2. **Il link è scritto nel codice** (`SHARE_URL`): se il sito cambia indirizzo serve una nuova versione (`PROJECT_STATE.md` §13, n. 13).
3. **Il messaggio del ripiego non si cancella cambiando lingua.** L'elenco dei messaggi azzerati da `applyLang` non è stato toccato (richiesta: «Non toccare null'altro nel codice»): «Link copiato.» o «Copia questo link: …» restano nella lingua di prima fino al tocco successivo. Compare solo senza menu «Condividi» o se Android lo rifiuta: sul telefono, di norma, non si vede mai.
4. **Interpretazioni:** «sopra la versione 1.3.1 in fondo come ora in impostazioni» = subito sopra la riga del piè di pagina (quindi sotto «Ripristina impostazioni predefinite»); «il tasto condividi che deve inviare il link» = il menu «Condividi» di Android (scegli tu l'app), non WhatsApp o altro fisso; il testo manda solo il titolo «Ciuchino Level» e il link, senza frase d'invito (non richiesta); nel codice il testo è «Ti piace Ciuchino? Dillo ad un amico!» e a schermo è maiuscolo come ogni pulsante dell'app.
5. **Due tocchi rapidi:** il secondo trova il menu già aperto (Android risponde con un errore) e l'app copia il link e lo dice, senza danni.

### Verifiche
- `node tests/run-all.mjs`: **305 controlli** superati (invariati). `node tests/mutation-check.mjs`: **26 su 26** modifiche rilevate. `node tools/build.mjs --check`: i 7 file ricostruiti coincidono con `release/`. `node tools/verify-release.mjs`: tutte le impronte coincidono.
- `python3 tests/ui/run-ui.py`: **1.461 controlli** nel browser (erano 1.359), di cui **102 nuovi** in `tests/ui/ui_test_share.py`: posizione e testo del pulsante, menu finto (una richiesta per tocco, link e titolo giusti, nient'altro), menu chiuso senza scegliere, menu rifiutato o già aperto, senza menu, senza appunti, il messaggio che sparisce, dati salvati invariati, inglese, 320/360/412 px in chiaro e scuro (link lungo che va a capo, contrasto ≥ 4,5:1, riga della versione non coperta dalla barra delle schede), «Ripristina» che funziona come prima.
  Un controllo prova anche che **la scheda Impostazioni ha solo due elementi in più della V1.3**. Prova di rottura fatta **a mano** su copie temporanee (lo script non fa parte del pacchetto; `release/` non è stato toccato): con il link sbagliato di una lettera, senza la barra finale, con http, con il tocco non collegato, con il menu chiuso trattato come errore, con il messaggio sbagliato, con un dato in più inviato, con il messaggio vuoto che occupa spazio e senza la copia di ripiego, il test nuovo **fallisce sempre** (9 prove su 9), come deve.
- Nei test esistenti cambiano solo i nomi di versione: `pwa_test.py` (cache `camper-in-piano-v1.3.1`), `ui_test_install.py` e `ui_test_v7.py` (piè di pagina «versione 1.3.1»), `_paths.py` e `tools/verify-release.mjs` (file ufficiale), `run-ui.py` (registra il test nuovo). Le schermate: `docs/screenshots/12-pulsante-condividi.png`.
- **Limite:** sono simulazioni su un computer; il pulsante e l'aggiornamento non sono stati provati sul telefono (`PROJECT_STATE.md` §10, n. 26–28).

---

## [1.3.0] — 2026-12-05 — Domanda «a sinistra o a destra?» prima dell'orizzontale, ritorno verso la cabina, tolleranza da confermare, predefinita 0,7°

**Richiesta (2026-12-05, 15:49):** «Quando premi visualizzazione fullscreen orizzontale dobbiamo chiedere se il dispositivo sarà ruotato verso destra o verso sinistra e modificare l'impostazione. Quando mettiamo in verticale spostiamo sempre di default la visualizzazione verso telefono verso la cabina.
Quando cambiamo la tolleranza chiediamo di salvare oppure no (a volte capita per errore mentre si fa lo scroll). Di default questo valore deve essere 0,7°.»
Tre modifiche: (1) la domanda sul lato di rotazione, che cambia «Parte alta del telefono verso»; (2) il ritorno in verticale che rimette sempre la parte alta verso la cabina; (3) la conferma prima di salvare la tolleranza, con 0,7° come valore predefinito.

**File ufficiale:** `CiuchinoLevel_V1.3.html` — 399.937 byte — SHA-256 `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964`. È identico, byte per byte, a `release/index.html`.
La V1.0, la V1.1 e la V1.2 ufficiali restano **intatte** in `archivio/` (SHA-256 nel file `SHA256SUMS.txt`).

### Aggiunto nell'app
- **Domanda prima dell'orizzontale** (modifica 1). Toccando l'icona in alto a destra del disegno, oppure «Orizzontale fisso» in Impostazioni › Visualizzazione, compare una finestra al centro: «**Da che parte ruoti il telefono?**» con tre pulsanti, **A sinistra** (con il disegno del telefono ruotato a sinistra), **A destra** (ruotato a destra) e **Annulla**.
  La risposta imposta «Parte alta del telefono verso» (`S.orient`) su **Sinistra** o **Destra** e solo dopo parte la vista orizzontale (schermo intero e blocco in orizzontale, come prima). *Annulla*, il tasto Esc o un tocco fuori dalla finestra **non cambiano niente**: si resta in verticale, con la scelta di prima.
  La domanda c'è **solo quando le misure vengono dal telefono**; con un sensore esterno (Bluetooth o USB) il telefono non misura e «Parte alta…» non si usa: si va subito all'orizzontale, senza domanda e senza toccare quella scelta. Al riavvio con la vista orizzontale già attiva non si chiede niente (la risposta è già salvata).
- **Ritorno in verticale** (modifica 2). Passando dall'orizzontale al verticale con «Verticale» (vista orizzontale) o con «Torna a verticale» (l'invito a ruotare), «Parte alta del telefono verso» torna sempre su **Cabina**, qualunque fosse la scelta di prima (anche Retro, Destra o Sinistra). Vale solo con il telefono come sensore.
  Nel codice: in `setView`, quando la vista passa a `portrait` e `S.orient` non è `PORTRAIT_ORIENT` (`'front'`).
- **Tolleranza da confermare** (modifica 3). Il cursore della tolleranza (Impostazioni › Il tuo camper) mostra il valore mentre lo si sposta, ma **non lo salva e non lo usa**. Un attimo (0,35 s) dopo l'ultimo spostamento compare «**Salvare la nuova tolleranza?**» con «Da ±0,7° a ±1,2°. Se hai toccato il cursore senza volerlo, scegli Non salvare.»
  e due pulsanti, **Non salvare** e **Salva**. Solo *Salva* cambia e salva la tolleranza. *Non salvare*, Esc o un tocco fuori rimettono il cursore sul valore di prima; il fuoco parte su *Non salvare* (la scelta sicura). Più spostamenti ravvicinati (o tre frecce da tastiera) fanno **una** domanda sola, con l'ultimo valore;
  se si torna al valore di prima, o si cambia scheda prima che la domanda scatti, non succede niente e il cursore torna al valore salvato.
- **Tolleranza predefinita 0,7°** (era 0,6°; `DEFAULTS.tol`). Vale per chi parte da zero e per «Ripristina impostazioni predefinite». **Chi aveva ancora il vecchio predefinito passa a 0,7°**: i dati salvati dalla V1.2 o prima con tolleranza **esattamente 0,6** (e senza il nuovo campo `dv`) diventano 0,7 una volta sola, perché 0,6 era il vecchio predefinito e
  non si può distinguere da una scelta fatta a mano. Dopo il primo salvataggio i dati portano `dv: 1`: da allora uno **0,6° scelto a mano resta 0,6°**. Qualunque altro valore (0,5, 0,8, 0,7…) non si tocca. Lo stesso vale per una copia di sicurezza (`exportData` ora scrive anche `dv`; una copia senza `dv` con 0,6° diventa 0,7°).
  Il codice sta nel nuovo blocco `// ==== SETTINGS START/END ====` (`DEFAULTS`, `OLD_TOL`, `DATA_VER`, `PORTRAIT_ORIENT`, `landOrient`, `migrateTol`), che i test Node leggono e provano come gli altri blocchi puri.
- **Finestra delle domande** (`openDialog`, `#dlg`). Un piccolo componente riutilizzabile: una domanda alla volta, con lo sfondo scurito; il resto dell'app è fermo (`inert`); il fuoco resta dentro la finestra (Tab e Maiusc+Tab girano fra i pulsanti); Esc e il tocco fuori valgono «annulla»;
  il tocco che l'ha aperta non la chiude (il tocco fuori conta solo dopo mezzo secondo); al termine il fuoco torna dov'era; ruolo `dialog` modale con titolo e testo collegati per i lettori di schermo; pulsanti da almeno 56 px; contrasto: titolo e pulsanti 14–16:1, testo 6,4–7,1:1 (chiaro e scuro); trascinando il dito sulla finestra la pagina sotto non scorre (`overscroll-behavior: contain`).
  Per aggiungere un'altra domanda basta chiamare `openDialog({ title, text, buttons, cancel, focus })`.
- **Inglese:** sette voci in più nel dizionario `EN` (371 in tutto, erano 364; più i due testi modificati, piè di pagina e aiuto di «Visualizzazione»): «Which way do you turn the phone?», «To the left», «To the right», «Save the new tolerance?», «From ±{from}° to ±{to}°. If you touched the slider by accident, choose Don’t save.», «Don’t save», e il testo lungo della prima domanda.
- **Etichette di versione:** il piè di pagina dice «versione 1.3» (in inglese «version 1.3»); la cache del service worker si chiama `camper-in-piano-v1.3` (la V1.2: `camper-in-piano-v1.2`); il testo di aiuto di «Visualizzazione» spiega la domanda e il ritorno verso la cabina. Alla prima apertura dopo la pubblicazione il telefono scarica la versione nuova (si vede alla seconda apertura) e cancella la vecchia memoria.
- **Dati salvati:** un campo in più, `dv` (versione dei dati, ora 1), nel salvataggio nel telefono e nella copia di sicurezza (che resta `v: 2`). Le versioni precedenti lo ignorano. La chiave `camper-in-piano.v1` non cambia: piani e impostazioni restano.

### Interpretazioni adottate (l'utente non ha risposto alle domande: si cambiano con una costante o una riga)
1. **«Ruotato verso destra o sinistra»** = da che parte punta la **parte alta** del telefono rispetto al camper: «A destra» → *Destra*, «A sinistra» → *Sinistra* (le due scelte che «Parte alta del telefono verso» già aveva). Il telefono ruotato a destra è quello ruotato in senso orario.
2. **La domanda solo con il telefono come sensore**; con un sensore esterno si va diretti all'orizzontale (`askLand`).
3. **Annulla, Esc, tocco fuori = nessun cambiamento** e si resta in verticale.
4. **Il blocco della rotazione resta generico** (`screen.orientation.lock('landscape')`): non si forza un lato preciso. L'app **si fida della risposta**: non controlla da che parte il telefono è davvero girato.
5. **«Sempre di default verso la cabina»** = ogni volta che si torna al verticale dalla vista orizzontale (con «Verticale» o «Torna a verticale»), anche se prima era Retro; non al riavvio dell'app, non ripristinando una copia, non con un sensore esterno.
6. **«Quando cambiamo la tolleranza chiediamo di salvare»** = una conferma dopo lo spostamento del cursore (non a ogni passo), con «Non salvare» come scelta preselezionata e come effetto di Esc e del tocco fuori.
7. **«Di default 0,7°»** vale anche per chi ha già 0,6° salvato dalla V1.2 (passa a 0,7° una volta, vedi sopra): 0,6° era il vecchio predefinito e quasi sempre non era una scelta. Se si preferisce lasciare in pace i dati vecchi, basta togliere la chiamata a `migrateTol` in `load()` e in `importBackup()`.

### Trovato e corretto durante le prove
- Con la domanda aperta, **trascinare il dito sulla finestra faceva scorrere la pagina sotto** (provato con tocchi veri: la pagina scorreva di 154 px). Aggiunto `overscroll-behavior: contain` alla finestra: ora la pagina sotto resta ferma (0 px). Lo sfondo scurito era già a posto.

### Cambiato solo nei test e negli strumenti (non nell'app)
- **Nuovo test dei calcoli** (Node): `tests/test-settings.mjs` (16 controlli: tolleranza predefinita 0,7°, il resto dei valori predefiniti uguale alla V1.2, gli stessi limiti del cursore, `migrateTol` su dati vecchi e nuovi e su valori strani, `landOrient` e `PORTRAIT_ORIENT`). `tests/run-all.mjs` lancia 7 file: **305 controlli** (289 nella V1.2).
- **Nuovo test nel browser** (Python + Playwright): `tests/ui/ui_test_v13.py` (112 controlli: la domanda e i suoi pulsanti, le due risposte, il ritorno a Cabina con «Verticale» e con «Torna a verticale», partenza da «Retro», Annulla / Esc / tocco fuori, il doppio tocco, da tastiera, da Impostazioni, con il sensore esterno,
  riavvio in orizzontale, la finestra a 320, 360 e 412 px in chiaro e scuro con contrasti e dimensioni, telefono ruotato con la domanda aperta, la pagina sotto che non scorre con tocchi veri; tolleranza: predefinita 0,7° e prova con 0,65°, valore mostrato ma non salvato, ritardo di 0,35 s, Salva, Non salvare, Esc, tocco fuori,
  più spostamenti = una domanda, ritorno al valore di prima, cambio di scheda, frecce da tastiera con il fuoco che torna sul cursore, ripristino delle impostazioni, un vero tocco sul cursore, inglese, tema scuro; dati vecchi e nuovi con 0,6° e copie di sicurezza con e senza `dv`).
- **Test adattati:** `ui_test_golandscape.py` (44: l'icona ora apre prima la domanda; da tastiera Invio/Spazio; inglese), `ui_test_land.py` e `ui_test_lang.py` (rispondono alla domanda; in inglese «Tilt within ±0.7°»), `ui_test_v7.py` («versione 1.3»; il calcolo di controllo `after()` usa 0,7°;
  prima della buca da 5 cm un punto lontano dal piano, perché con 0,7° dal verde si esce solo oltre 0,875° e il rollio di quella buca è 0,8°: non è un difetto dell'app, è l'isteresi del verde), `ui_test_install.py` e `pwa_test.py` (nomi di versione), `test-i18n.mjs` (testo fisso «±0,7°»),
  `tests/ui/_paths.py`, `uihelp.py` (funzioni `dlg_answer`, `ask_land`), `run-ui.py` (una suite in più), `tools/verify-release.mjs` e `package.json` (1.3.0).
- **Controllo a mutazioni:** da 21 a **26** errori inseriti di proposito (tolleranza predefinita di nuovo 0,6°; passaggio dei dati nuovi anch'essi a 0,7°; passaggio di ogni tolleranza e non solo di 0,6°; «A sinistra» e «A destra» scambiati; parte alta che non torna verso la cabina). **Tutti rilevati.**
- `SHA256SUMS.txt` comprende anche `archivio/CiuchinoLevel_V1.2.html`.
- **Totali:** 305 controlli sui calcoli (289 nella V1.2), 1.359 nel browser (1.244), mutazioni 26 su 26 (21).

### Invariato
Il calcolo dei consigli (`computeLifts`, costanti, arrotondamento, memoria del consiglio), il neon, la lettura dei sensori (telefono, Bluetooth, USB), il raglio, i modelli di cunei, la PWA: **nessuna riga cambiata**. I blocchi `CORE`, `PARSERS`, `BRAY` e `PWA` sono identici, byte per byte, a quelli della V1.2;
cambiano il dizionario `I18N` (sette voci nuove e due testi modificati: il piè di pagina e l’aiuto di «Visualizzazione») e nasce il blocco puro `SETTINGS`. Il resto delle modifiche sta nell'interfaccia (`setView`, `requestView`, `askLand`, `openDialog`, `askTol`, `load`, `save`, `exportData`, `importBackup`) e nel CSS e HTML della finestra.

### Problemi noti della V1.3 (non corretti, solo documentati)
Elenco completo in `PROJECT_STATE.md`, §10 (nuovi: n. 22–25; il n. 16 è aggiornato). In sintesi:
- **Mai provata sul telefono.** Le due domande sono provate su Chrome del computer, con schermo intero e blocco della rotazione simulati: non sul Pixel 9 Pro XL, non su un monitor in cast.
- **L'app si fida della risposta** «A sinistra / A destra»: se si risponde un lato e il telefono viene girato dall'altro, beccheggio e rollio risultano capovolti e l'app non se ne accorge. Un controllo automatico (per esempio con `screen.orientation.angle`) non è stato fatto né verificato su un telefono.
- **Il tasto «indietro» di Android** con la domanda aperta non la chiude (la finestra non ha una voce nella cronologia): fa quello che fa sempre.
- **Il ritorno a «Cabina» è sempre**, anche per chi tiene il telefono in verticale con un'altra scelta (per esempio Retro): dovrà rimetterla (richiesta dell'utente).
- **Con 0,7° il verde è un po' più largo** (in piano fino a 0,7°, e una volta in piano si resta verdi fino a 0,875°). Il limite dei cunei che «rimbalzano» (§10, n. 16) col predefinito 0,7° non tocca più nessun modello; ricompare con tolleranze più strette (Premium sotto 0,7°).
- Tornando a una versione precedente dell'app, il campo `dv` si perde: uno 0,6° scelto a mano nella V1.3 diventerebbe 0,7° alla riapertura con la V1.3 (caso raro, non gestito).

---

## [1.2.0] — 2026-12-05 — Neon rosso/arancione, «non è possibile mettere in piano», icona per lo schermo intero in orizzontale, lingua italiano/inglese

**Richiesta (2026-12-05):** tre modifiche. (1) Un'icona nella pagina in verticale per passare direttamente allo schermo intero in orizzontale, «in maniera simile a come avviene» dalle Impostazioni.
(2) «In impostazioni aggiungiamo la selezione lingua e iniziamo traducendo tutto eventualmente in inglese». (3) Un **neon**: con il camper in movimento, se con i cunei scelti (più 15 cm di tolleranza) non è possibile metterlo in piano,
il camper lampeggia lentamente di **rosso**; quando ci si avvicina a un piano che si può migliorare lampeggia molto lentamente di **arancione**; quando la bolla è in tolleranza smette; l'effetto deve essere «quasi un neon che illumina lo sfondo».
La modifica 3 è stata prima mostrata da sola come anteprima (un HTML con comandi di prova); l'utente l'ha approvata («Il test è passato, mi piace») e ha aggiunto una **regola**:
*con il neon rosso l'app deve dire «NON È POSSIBILE METTERE IN PIANO» invece di indicare quante ruote alzare e di quanto; solo con il neon arancione indica quante ruote alzare.*

**File ufficiale:** `CiuchinoLevel_V1.2.html` — 390.619 byte — SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`. È identico, byte per byte, a `release/index.html`.
La V1.0 e la V1.1 ufficiali restano **intatte** in `archivio/` (SHA-256 nel file `SHA256SUMS.txt`).

### Aggiunto nell'app
- **Neon** (modifica 3). Un livello di luce dietro il disegno del camper che illumina lo sfondo come un'insegna al neon: **rosso** (ciclo di 2,4 s: spento, accensione a scatto come un tubo a gas, acceso, si spegne piano) e **arancione**
  (ciclo di 5,2 s: un respiro lento, senza scatti). In piano il neon è spento (con una dissolvenza di 0,6 s). Il livello non intercetta i tocchi e non sposta nulla: è disegnato una sola volta e dell'animazione cambia solo l'opacità.
  Con «riduci movimento» attivo nel telefono la luce resta ferma (acceso fisso, senza lampeggio). Funziona sia nella vista verticale sia in quella orizzontale a schermo fisso.
- **Regola del rosso** (richiesta dell'utente). Con il neon rosso il banner dice **«Non è possibile mettere in piano»** («Cerca un punto meno inclinato.»), le quattro ruote del disegno restano senza numeri, l'elenco dei cunei è vuoto e gli avvisi sui cunei non compaiono:
  né quante ruote alzare né quanti centimetri. Con il neon **arancione** non cambia nulla rispetto alla V1.1: «Solleva N ruote», centimetri e gradino per ogni ruota. Bolla, beccheggio e rollio restano sempre visibili.
- **Quando è rosso, quando arancione** (nel blocco `CORE`: `NEON_MARGIN`, `NEON_HYST`, `neonNeed`, `neonKind`). Si guarda l'altezza che serve sotto la ruota più bassa (`R + P`, in cm).
  **Rosso** se supera il gradino più alto del modello di cunei scelto **più 15 cm** (`NEON_MARGIN`); altrimenti **arancione**; **spento** se il camper è in piano (entro la tolleranza).
  Isteresi di 2 cm (`NEON_HYST`): per tornare da rosso ad arancione bisogna scendere di 2 cm sotto la soglia. Il testo e le ruote seguono subito la decisione; il lampeggio la segue con un piccolo ritardo
  (si accende dopo 0,3 s, cambia colore dopo 0,6 s, si spegne subito) perché con il camper in movimento le misure ballano e il neon non deve ripartire a ogni lettura.
- **Icona «schermo intero in orizzontale»** (modifica 1). In alto a destra del disegno, nella vista verticale: 44 × 44 px, nome per i lettori di schermo «Schermo intero in orizzontale». Un tocco fa la stessa cosa di Impostazioni › Visualizzazione › *Orizzontale fisso*:
  vista fissa, schermo intero e blocco in orizzontale (dove il browser li concede). Se il telefono è ancora in verticale compare l'invito a ruotarlo, già presente. Nella vista orizzontale l'icona non c'è (c'è già «Verticale»).
- **Lingua** (modifica 2). Primo riquadro di Impostazioni, «**Lingua · Language**», con due pulsanti: *Italiano* ed *English*. La scelta si salva in `settings.lang` e resta alla riapertura. **Si parte sempre in italiano** (nessun rilevamento automatico della lingua del telefono).
  In inglese è tradotto **tutto**: schede, impostazioni, banner, avvisi, ruote, elenco dei cunei, piani, copia di sicurezza, pannello «Installa come app», diagnostica, errori dei sensori, testi per i lettori di schermo (`aria-label`), suggerimenti, titoli, `<html lang>` e messaggio senza JavaScript (bilingue).
  I numeri seguono la lingua: virgola in italiano, punto in inglese (il campo accetta tutti e due). «Ripristina impostazioni» e il ripristino di una copia di sicurezza **non cambiano la lingua**.
- **Etichette di versione:** il piè di pagina dice «versione 1.2» e la cache del service worker si chiama `camper-in-piano-v1.2`. Alla prima apertura dopo la pubblicazione il telefono scarica la versione nuova (si vede alla seconda apertura) e cancella la vecchia memoria;
  piani e impostazioni salvati (`camper-in-piano.v1`) non si toccano.

### Come funziona la lingua (per chi continua il progetto)
- I testi italiani del codice sono **la chiave**: `t('Solleva {n} ruote', { n })` restituisce il testo italiano tale e quale (nessun costo in italiano) oppure la voce del dizionario `EN` (**364 voci** nel blocco `// ==== I18N START/END ====`).
  Un testo senza voce in inglese si vede in italiano e viene registrato in `window.__i18nMiss`: i test lo controllano e falliscono.
- Il codice HTML fisso si traduce da solo: `registerStatic()` ricorda i testi originali (nodi di testo, `aria-label`, `placeholder`, `title`) e `translateStatic()` li sostituisce o li ripristina. Cambiare lingua ridisegna la pagina senza ricaricarla.
- I messaggi di errore prodotti dai blocchi `PARSERS`, `BRAY`, `PWA` (che restano in italiano, byte per byte come nella V1.1) si traducono al momento di mostrarli (`msgText`, `noteText`).
- Per aggiungere una terza lingua: una voce in `LANGS`, `LANG_NAME`, `LOCALE` e un dizionario come `EN` (`PROJECT_STATE.md`, §13, n. 8).

### Interpretazioni adottate (l'utente non ha risposto alle domande: si cambiano con una costante o una riga)
1. **«15 cm di tolleranza»** = 15 cm **oltre il gradino più alto** del modello scelto (il camper è «rosso» quando serve più di quella quota sotto la ruota più bassa). La costante è `NEON_MARGIN` nel blocco `CORE`.
2. **Il neon è attivo sia in movimento sia da fermo**: la richiesta parlava del camper in movimento, ma spegnere il neon da fermo lascerebbe senza segnale proprio quando si sta decidendo dove fermarsi.
3. **In tolleranza il neon si spegne**; lo stato verde («In piano») che già c'era resta com'è (nessun neon verde).
4. **Modifica 1:** l'icona porta alla stessa vista di *Orizzontale fisso* (vista fissa + schermo intero). Nella richiesta l'ultima parola era «verticale»: letta come «orizzontale».
5. **Lingua:** predefinita l'italiano, senza rilevamento automatico; il ripristino e la copia di sicurezza la conservano.
6. **Fascia arancione estesa:** se serve più del gradino più alto ma meno di quella quota + 15 cm, il neon è arancione e l'app si comporta come nella V1.1 (compare anche «oltre il cuneo (max X cm)» e l'avviso «Serve più di X cm…»).

### Cambiato solo nei test e negli strumenti (non nell'app)
- **Nuovi test dei calcoli** (Node, leggono `release/index.html`): `tests/test-neon.mjs` (24 controlli: margine e isteresi; in piano → spento anche se prima era rosso; soglie con cunei a mano e con Level Up, Jumbo e Premium; isteresi di 2 cm;
  ±9° a passi di 0,3° con solo tre esiti possibili; con il rosso nessuna combinazione di cunei «ci sta»; confine rosso/arancione esatto per quattro modelli) e `tests/test-i18n.mjs` (18 controlli: ogni testo italiano del codice, delle tabelle e della pagina ha la sua traduzione;
  nessuna voce inutilizzata, doppia o vuota; segnaposto `{nome}` uguali nelle due lingue; nessuna traduzione uguale all'italiano o con parole italiane; apostrofi e virgolette curvi; nessun testo italiano dimenticato fuori da `t()`; lingua predefinita italiano; messaggio del rosso nelle due lingue).
  `tests/run-all.mjs` lancia 6 file: **289 controlli** (247 nella V1.1).
- **Nuovi test nel browser** (Python + Playwright): `tests/ui/ui_test_neon.py` (46 controlli: in piano / arancione / rosso con banner, sottotitolo, ruote ed elenco; periodi 2,4 s e 5,2 s; il neon non intercetta i tocchi, non fa scorrere la pagina e non sposta il disegno;
  confini a 24 e 26 cm, isteresi, nessun lampeggio a ogni misura; Premium e cunei da 20 cm; senza segnale; dissolvenza in piano; «riduci animazioni»),
  `tests/ui/ui_test_golandscape.py` (41: l'icona c'è in verticale, è un pulsante da almeno 44 px in alto a destra, ha il nome per i lettori di schermo, si raggiunge da tastiera, non copre testi né ruote a molte larghezze, contrasto 3:1 in chiaro e scuro; un tocco → vista orizzontale fissa, schermo intero e blocco;
  invito a ruotare, ritorno a «Verticale», più ingressi di seguito; stessa cosa di «Orizzontale fisso» in Impostazioni; tastiera; nascosta nelle altre schede e in orizzontale; inglese; funziona anche senza schermo intero) e
  `tests/ui/ui_test_lang.py` (183: si parte in italiano anche con un telefono in inglese; scelta e persistenza; in inglese nessuna parola italiana e nessun testo senza traduzione in tutte le schede, nel banner, nelle ruote, nei piani, nella copia di sicurezza, nelle impostazioni, nei sensori, nella diagnostica,
  nel pannello di installazione e nei casi «senza https» e «senza sensori»; numeri con il punto; ritorno in italiano identico alla pagina di partenza; ripristino e copia di sicurezza non cambiano la lingua; vista orizzontale in inglese a più misure).
- `ui_test_land.py` (il neon non conta come elemento fuori dal palco; il primo riquadro di Impostazioni è la lingua), `ui_test_install.py` e `ui_test_v7.py` («versione 1.2»; in `ui_test_v7.py` anche l'ordine dei riquadri di Impostazioni, che ora comincia da «Lingua»), `pwa_test.py` (cache `v1.2`), `run-ui.py` (tre suite in più), `tests/ui/_paths.py`, `tools/verify-release.mjs` e `package.json` (1.2.0): nomi di file e di versione.
- **Controllo a mutazioni:** da 13 a **21** errori inseriti di proposito. I nuovi otto: margine del neon di 10 cm invece di 15; nessuna isteresi tra rosso e arancione; neon acceso anche in piano; soglia che ignora l'altezza dei cunei;
  rosso e arancione scambiati; traduzione mancante; segnaposto sbagliato in una traduzione; traduzione rimasta in italiano. **Tutti rilevati.** Il controllo ora prova prima la copia intatta (deve passare), poi ogni errore.
- `SHA256SUMS.txt` comprende anche `archivio/CiuchinoLevel_V1.1.html`.
- **Totali:** 289 controlli sui calcoli (247 nella V1.1), 1.244 nel browser (974), mutazioni 21 su 21 (13).

### Invariato
Il calcolo dei consigli (`computeLifts`, costanti, arrotondamento, memoria del consiglio), la lettura dei sensori (telefono, Bluetooth, USB), il raglio, le impostazioni dei cunei e dei modelli, la PWA e il formato dei dati salvati: **nessuna riga cambiata**.
Aggiunti al blocco `CORE` soltanto `NEON_MARGIN`, `NEON_HYST`, `neonNeed` e `neonKind`; i blocchi `PARSERS`, `BRAY` e `PWA` sono identici, byte per byte, a quelli della V1.1. Il formato del salvataggio ha un campo in più, `settings.lang`, che le versioni precedenti ignorano e questa riempie con «it» se manca.

### Problemi noti della V1.2 (non corretti, solo documentati)
Elenco completo in `PROJECT_STATE.md`, §10 (nuovi: n. 18–21). In sintesi:
- Il neon e l'inglese sono provati **solo su un computer** (Chromium con sensori simulati): non sul telefono, non sul monitor in cast, non sul camper. Il consumo di batteria con il neon acceso non è stato misurato.
- Le soglie del neon (15 cm, 2 cm di isteresi, ritardi di 0,3 e 0,6 s) sono **interpretazioni** della richiesta fatte dall'assistente che ha scritto la V1.2, scelte con prove simulate: vanno confermate con l'uso.
- L'inglese è stato scritto dall'assistente e **non è stato riletto da una persona di madrelingua**.
- Restano tutti i problemi della V1.1: mai provata sul camper con inclinazioni reali; parser WitMotion mai provato con un sensore vero; tolleranza troppo stretta per il primo gradino del Premium (§10, n. 16).

---

## [1.1.0] — 2026-12-04 — Due modelli di cunei in più: Fiamma Level Up Jumbo e Fiamma Level Up Premium

**Richiesta:** «Aggiungiamo all'applicazione alcuni altri cunei», con la schermata dell'inserzione Amazon.it del *Fiamma 97901-053 Kit Level Up Jumbo* (disegno quotato 14 / 11 / 6 cm, 58 × 24 cm) e, fra le miniature,
il Level Up standard (13 / 10 / 7 / 4 cm, 57 × 20 cm: già presente nell'app) e un cuneo grande (83 × 26–31 cm, quote 20 / 17 / 13 / 7 cm). Aggiunti i due modelli che mancavano.

**File ufficiale:** `CiuchinoLevel_V1.1.html` — 338.119 byte — SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`.
È identico, byte per byte, a `release/index.html`. La V1.0 ufficiale resta **intatta** in `archivio/CiuchinoLevel_V1.0.html` (SHA-256 `e4a70f3f…3a1`).

### Aggiunto nell'app
- **Fiamma Level Up Jumbo**: gradini **6 · 11 cm** (due soli gradini; kit da due cunei, 58 × 24 cm).
- **Fiamma Level Up Premium**: gradini **7 · 13 · 17 cm** (set da due cunei, 83 × 31 × 20 cm).
- Nel menu delle Impostazioni i modelli sono ora sei, in quest'ordine: Fiamma Level Up, Jumbo, Premium S, Premium, Thule Levelers, Milenco Quattro 3. Il menu e il testo dei gradini si costruiscono da soli dall'elenco `WEDGE_PRESETS`: nessuna funzione è stata cambiata.
- **Etichette di versione:** il piè di pagina dice «versione 1.1» (era «versione 7») e la cache del service worker si chiama `camper-in-piano-v1.1` (era `camper-in-piano-v7`). Al primo avvio dopo la pubblicazione il telefono scarica la versione nuova
  (si vede alla seconda apertura dell'app) e cancella la vecchia memoria; piani e impostazioni salvati (`camper-in-piano.v1`) non si toccano.

**Come sono stati ricavati i gradini.** Nei disegni di Fiamma la quota più alta è l'altezza *totale* del cuneo, con il fermo di fine corsa (circa 3 cm): Level Up 13 = 10 + 3, Jumbo 14 = 11 + 3, Premium 20 = 17 + 3.
La ruota poggia sui gradini, quindi nell'app si usano gli altri: Jumbo 6 · 11, Premium 7 · 13 · 17. Le quote coincidono con le schede di rivenditori (Camperlands per il Jumbo, Berger Camping UK per il Premium).
Un rivenditore elencava invece per il Jumbo tre livelli 4 · 7 · 10 (quelli del Level Up standard, probabile scheda copiata): si è seguito il disegno dell'utente. Nessuna altezza è stata misurata su un cuneo vero (`PROJECT_STATE.md`, §10, n. 17).

**Nessun'altra modifica all'app.** Il blocco `CORE` differisce dalla V1.0 solo per le due righe dei modelli e un commento; i blocchi `PARSERS`, `BRAY` e `PWA` (sensori, Bluetooth e USB, raglio, installazione) sono identici, byte per byte.
L'algoritmo di calcolo non è stato toccato.

### Limite noto emerso con i nuovi modelli (non corretto, documentato)
- **Tolleranza troppo stretta per il primo gradino** (`PROJECT_STATE.md`, §10, n. 16). Con il **Premium** (primo gradino 7 cm) alla tolleranza predefinita 0,6° circa 1 terreno simulato su 70 (22 su 1605) non arriva mai in piano:
  i cunei «rimbalzano» fra davanti e dietro. Da 0,61° in su (quindi con il valore 0,7° del cursore delle Impostazioni) nessuno. Il **Jumbo** (primo gradino 6 cm) ha lo stesso limite più in basso: nessun caso a 0,6°, il 4,5% a 0,5°.
  Regola pratica: metà del primo gradino deve stare dentro passo × sin(tolleranza). Il limite esisteva già, per tolleranze molto strette, con i modelli della V1.0 (a 0,3°); non era stato misurato.
  La V1.1 non lo corregge né lo segnala: la richiesta era aggiungere modelli e il calcolo non si tocca senza un motivo e una prova.

### Cambiato solo nei test e negli strumenti (non nell'app)
- `tests/test-core.mjs`: da 121 a **133** controlli. Sei modelli (nomi in ordine, id unici, almeno due gradini ciascuno); le quote di Jumbo e Premium; nuova sezione 18 (Jumbo a 1° di beccheggio, a 1° di rollio e a 3° «oltre il cuneo»; Premium a 3° e a 4°;
  metà del primo gradino contro la tolleranza); le prove sul modello fisico del Premium usano la tolleranza 0,7° (`testTol`); controllo del limite di §10, n. 16 (Premium a 0,6°, 0,62°, 0,65°, 0,7°; Jumbo a 0,6° e 0,5°).
- `tests/ui/ui_test_v7.py`: da 119 a **132** controlli (menu con sei modelli, quote, consiglio atteso, «oltre il cuneo» del Jumbo, Premium a 3°). `tests/ui/pwa_test.py` e `tests/ui/ui_test_install.py`: nuovo nome della cache e del piè di pagina.
  `tests/ui/_paths.py`, `tools/verify-release.mjs`, `package.json` (1.1.0): nome del file ufficiale e versione.
- Totali: **247** controlli sui calcoli (235), **974** nel browser (961), controllo a mutazioni 13 su 13.
- `tools/study-advice.mjs`: il generatore casuale ora riparte dallo stesso seme a ogni configurazione (prima era uno solo per tutte le righe, e aggiungere un modello spostava i terreni dei successivi).
  Le percentuali dei modelli già presenti sono perciò un poco diverse da quelle della V1.0 (altri terreni casuali, stesso calcolo): tabella nuova in `PROJECT_STATE.md`, §10, n. 6.
- `SHA256SUMS.txt` comprende anche `archivio/CiuchinoLevel_V1.0.html`.

---

## [1.0.0] — 2026-12-01 — Primo rilascio ufficiale: «Ciuchino Level V1.0»

**Congelamento della build interna 7.** La richiesta era: fissare lo stato attuale, **senza cambiare il funzionamento e senza nuove funzioni**, e rendere il progetto indipendente
dalla chat e dall'intelligenza artificiale con cui è stato scritto.

**File ufficiale:** `CiuchinoLevel_V1.0.html` — 337.656 byte — SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`.
È identico, byte per byte, a `release/index.html` e alla build 7 consegnata subito prima del congelamento.

### L'app (invariata)
Nessuna riga dell'app è stata modificata. Per questo il piè di pagina dice ancora «Camper in Piano · versione 7» e la cache del service worker si chiama `camper-in-piano-v7`:
**V1.0 = build interna 7**. Funzioni presenti (descritte in `PROJECT_STATE.md`, §9):

- Livella per camper con bolla, beccheggio e rollio, **consiglio per ruota** (centimetri e gradino del cuneo) e banner «Solleva N ruote» / «Basta un cuneo» / «In piano».
- **Modello a sospensione cedevole**: un cuneo alto *h* sotto una sola ruota inclina il camper di *h*/2 su entrambi gli assi; soluzione esatta con al massimo due ruote; scelta fra i gradini veri con un punteggio
  in unità di tolleranza; **arrotondamento per eccesso**; memoria del consiglio contro lo sfarfallio.
- Cunei: modelli preimpostati (Fiamma Level Up, Fiamma Level Up Premium S, Thule Levelers, Milenco Quattro 3) o a mano (gradino e altezza massima, anche rampa continua); impostazione **2 o 3 cunei**.
- Piani memorizzati (con il camper in piano) con compensazione dell'inclinazione del telefono; più piani; copia di sicurezza a testo.
- Sensori del telefono (4 orientamenti) e **sensori IMU esterni** via **Bluetooth** (testo/Nordic UART, WitMotion, personalizzato) e **USB** (testo, WitMotion).
- Rilevamento del movimento, isteresi del verde, bip e vibrazione, **raglio dell'asinello dopo 4 secondi di bolla verde costante**, schermo sempre acceso.
- **Vista orizzontale a schermo fisso** per il monitor in cast; tema chiaro/scuro; PWA installabile con uso senza rete e pannello di controllo dell'installazione.

### Aggiunto intorno all'app (non ne cambia il funzionamento)
- **Documentazione:** `README.md`, `PROJECT_STATE.md` (architettura, modello matematico, calibrazione, sensori, BLE/USB, stabilizzazione, problemi noti, decisioni da non cambiare), `CHANGELOG.md`, `FILES.md`, `SHA256SUMS.txt`.
- **Sorgenti** in `src/` e **build riproducibile** (`tools/build.mjs`): dai sorgenti si ricostruisce `release/` identico, byte per byte (`--check`).
- **Test dei calcoli** in `tests/` (Node, senza dipendenze): 235 controlli (calcoli 121, sensori esterni 43, raglio 27, installazione 44).
- **Test nel browser** in `tests/ui/` (Python + Playwright): 961 controlli in 8 file, con sensori, Bluetooth e porta seriale finti.
- **Controllo a mutazioni** (`tests/mutation-check.mjs`): 13 errori inseriti di proposito nel codice, tutti rilevati dai test.
- **Strumenti:** `tools/verify-release.mjs` (impronte SHA-256), `tools/study-advice.mjs` (statistiche sui consigli su terreni simulati), `tools/make_icons.py` (icone dall'immagine originale).
- **Schermate** di simulazione in `docs/screenshots/`.

### Cambiato solo nei test e negli strumenti (non nell'app)
- I percorsi dei test e degli strumenti sono ora relativi alla cartella del progetto (prima erano percorsi assoluti di una macchina di lavoro); i test leggono `release/index.html`.
- `tests/ui/ui_test_v7.py`: il controllo «rampa continua, una ruota sola bassa» accetta 9,3–9,7 cm invece di 9,4–9,5. Il valore esatto cade su un confine di arrotondamento (9,5 cm) e il rumore del simulatore
  (±0,003 cm) lo faceva oscillare fra 9,4, 9,5 e 9,6 (in 24 esecuzioni: 1, 15 e 8 volte). Era un controllo troppo stretto, non un difetto dell'app.
- `tests/ui/ui_test_v7.py`: tre controlli sulla stessa inclinazione (beccheggio 1,2°, rollio 1,0°, cunei a mano 2,5/10: quelli di «Personalizzato», «3 cunei» e «2 cunei») accettano ora tutti e due i consigli «10,0 · 5,0» e «10,0 · 2,5».
  Sono due consigli quasi alla pari (punteggio 1,39 e 1,42): quale appare dipende dal rumore delle prime letture, poi la memoria del consiglio lo tiene (in 40 prove: 5,0 nove volte su dieci, 2,5 una su dieci). Tutti e due lasciano il camper
  in tolleranza (il controllo fisico che segue resta invariato). Il problema è emerso durante la verifica del rilascio, ripetendo i test: erano controlli troppo rigidi, non un difetto introdotto; il comportamento è quello della build 7
  ed è descritto in `PROJECT_STATE.md`, §10, n. 7a.
- `tools/make_icons.py`: legge l'immagine originale da `src/assets/originali/` (prima aveva un percorso assoluto); verificato che riproduce le cinque immagini di `src/assets/` byte per byte.

### Problemi noti alla V1.0 (non corretti, solo documentati)
Elenco completo in `PROJECT_STATE.md`, §10. I principali:
- Mai provata sul camper con inclinazioni reali; le build 6 e 7 sono provate solo con test e simulazioni.
- Il parser del sensore WitMotion (WT9011DCL e famiglia) non è mai stato provato con un sensore vero; il fondoscala ±16 g è un'ipotesi; la porta USB su Android non è mai stata provata.
- iPhone/Safari non supportati e non provati.
- L'arrotondamento «per eccesso» è un compromesso: il 25–40% dei consigli simulati lascia il camper un po' corto ma entro la tolleranza, e l'interfaccia non lo segnala.
- Quando due consigli sono quasi alla pari, la stessa inclinazione può dare l'uno o l'altro (dipende dal rumore delle prime letture; poi la memoria del consiglio lo tiene). Tutti e due lasciano il camper in tolleranza.
- Con la rampa continua i centimetri mostrati possono variare di 0,1 cm col rumore.
- Il piano non avvisa se l'orientamento del telefono impostato è diverso da quello con cui è stato memorizzato.
- Il modello fisico (molle uguali, baricentro al centro) è un'ipotesi non misurata su un camper vero.

### Verifica del rilascio (2026-12-03)
Fatta su una copia nuova, scompattata dallo ZIP consegnato, su un computer Linux (Node 22.23.5, Python 3.13, Playwright 1.63.0, Chromium 157): **non** su un telefono e **non** con sensori veri.
- `node tests/run-all.mjs` → 235/235 · `python3 tests/ui/run-ui.py` → 961/961 · `node tests/mutation-check.mjs` → 13/13.
- `node tools/build.mjs --check` → i 7 file ricostruiti dai sorgenti coincidono con `release/`. `node tools/verify-release.mjs` → impronte tutte corrispondenti; `sha256sum -c SHA256SUMS.txt` → tutti OK.
- `tests/ui/ui_test_v7.py`, dopo i ritocchi descritti sopra, è stato ripetuto 6 volte di seguito: sempre 119/119. I test nel browser non sono deterministici (`PROJECT_STATE.md`, §10, n. 13).

---

## Storia precedente alla 1.0 (ricostruita)

> Ricostruita dalle richieste fatte durante lo sviluppo, **in ordine di tempo**; il progetto è iniziato attorno al 2026-11-22. La numerazione delle build 1–5 è approssimativa e può non coincidere con quella
> usata allora; le build 6 e 7 sono certe (l'impostazione dei cunei a 4 era della 6; l'attuale 2 o 3 è della 7). Non esistono i file delle versioni intermedie: restano solo la V1.0 e queste note.

- **Prima versione.** Livella per camper per il Pixel 9 Pro XL: bolla, beccheggio e rollio, piano memorizzato, indicazione di quali ruote salgono sui cunei.
- **Sensori del telefono.** La prima versione non trovava i sensori: aggiunte la diagnosi («nessun dato»: file locale, anteprima, permessi), la guida per usare un indirizzo https, i due tipi di sensore del telefono
  (`devicemotion` e `deviceorientation`), l'inversione del segno.
- **Predisposizione ai sensori IMU esterni.** Ingresso unico delle misure, profili Bluetooth (Nordic UART, WitMotion) e USB, profilo personalizzato, montaggio degli assi, riconnessione automatica, diagnostica.
  Il profilo WitMotion è scritto dalla documentazione del costruttore, in vista dell'acquisto di un WT9011DCL.
- **Vista orizzontale a schermo fisso** per il monitor del camper in cast, come opzione delle impostazioni (la vista verticale resta quella di sempre).
- **Raglio di conferma** dopo 4 secondi di bolla verde costante, con il file audio dell'utente.
- **Build 5 — Icona e installazione.** Icona «Ciuchino Level» fornita dall'utente, manifest e service worker, pannello «Installa come app» che spiega perché Chrome apre la pagina invece dell'app (problema visto sulla build 4 caricata su GitHub).
- **Build 6.** Scheda «Misure» rinominata «Impostazioni», con dentro la scelta di come è rivolto il telefono; **modelli di cunei** preimpostati (Fiamma Level Up e Premium S, Thule Levelers, Milenco Quattro 3); scelta di 2, 3 o 4 cunei;
  arrotondamento sempre per eccesso.
- **Build 7 (richiesta del 2026-11-29).** Cunei a **2 o 3** (il 4 è stato tolto: non serve; le impostazioni vecchie con 4 valgono 3); con 2 cunei si correggono rollio e beccheggio insieme; **un cuneo solo** quando una sola ruota è troppo bassa e
  le altre sono alla stessa altezza; modello a sospensione cedevole; scelta del consiglio con punteggio e margine contro i gradini troppo grandi; memoria del consiglio. Questa è la V1.0.

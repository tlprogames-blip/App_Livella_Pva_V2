# Donkey Level — Storico delle versioni

> **Che cos'è.** La storia di tutte le versioni dell'app dalla V1.0 alla **V1.6**, in un posto solo: date, file ufficiali (con il nome di allora e quello di oggi), dimensioni, impronte e prove. Il racconto di ogni versione, con le richieste dell'utente e le decisioni, è in `CHANGELOG.md`; il perché delle scelte e i problemi noti in `PROJECT_STATE.md`; per riprendere il lavoro in una nuova chat: `RIPARTIRE_QUI.md`.
> **V1.6 (2026-12-06): la tolleranza conta davvero.** È la V1.5 con due correzioni di logica chieste dall'utente: (1) con una tolleranza più larga il **rosso** comincia più in là e **l'arancione resta largo** (prima il rosso era fermo e l'arancione si restringeva, fino a quasi sparire), perché ora i centimetri che contano sono quelli per **entrare nella tolleranza** e non quelli per il centro perfetto; (2) **restando verde**, se la tolleranza scelta è più larga di ±0,5°, l'app mostra **in grigio** quali ruote alzare, e di quanto, per scendere entro **±0,5°** (il neon resta spento). **Non è dichiarata stabile** (non l'ha chiesto l'utente), ma della V1.6 è stata rifatta **tutta la serie di prove** (§1).
> **V1.5 (2026-12-06): il tema chiaro o scuro.** È la V1.4 con un **interruttore del tema** in Impostazioni (**Scuro** o **Chiaro**): l'app **parte sempre scura** e la scelta si salva; il tema non segue più quello del telefono. **Non è dichiarata stabile** (non l'ha chiesto l'utente), ma della V1.5 è stata rifatta **tutta la serie di prove** (§1): la si può dichiarare stabile quando l'utente lo vuole.
> **V1.4 (2026-12-06): il nome «Donkey Level».** È la V1.3.3 stabile con **soltanto i nomi cambiati**: il prodotto e il progetto si chiamano **Donkey Level**; dentro l'app, in italiano, si legge «Ciuchino Level», in inglese «Donkey Level», e dove non si può tradurre (nome dell'app installata, titolo della pagina) «Donkey Level». **Non fu dichiarata stabile**: della V1.4 fu rifatta solo una parte delle prove (§1); l'ultima versione dichiarata stabile resta la V1.3.3.
> **Chiusura stabile:** chiesta dall'utente il 2026-12-05 (sera) e conclusa il 2026-12-06, dopo le prove. La V1.3.3 non si modifica più; il progetto, che fino ad allora si chiamava «Ciuchino Level», si chiamò **Ciuchino Camper Level** fino alla V1.4 (§3).
> **Cautela sui numeri:** sono quelli scritti nei documenti di ciascuna versione al momento della consegna; solo per la V1.3.3 sono stati rifatti alla chiusura (`docs/verifiche/2026-12-05_V1.3.3-stabile.md`); per la V1.4 sono quelle di `docs/verifiche/2026-12-06_V1.4.md`, che **non** comprendono tutta la serie (§1); per la V1.5 sono quelle di `docs/verifiche/2026-12-06_V1.5.md`, con tutta la serie; per la V1.6 quelle di `docs/verifiche/2026-12-06_V1.6.md`, con tutta la serie. Le prove sono sempre **simulazioni su un computer** (Chrome del computer che si finge un telefono): non sono prove su telefoni veri.

## 1. In breve

| Versione | Data | Che cosa porta | File (nome di oggi) | Byte | Prove: calcoli / nel browser / rotture rilevate |
|---|---|---|---|---:|---|
| **V1.0** | 2026-12-01 | primo rilascio: congelamento della build interna 7 (nessuna funzione nuova) | `archivio/DonkeyLevel_V1.0.html` | 337.656 | 235 / 961 / 13 su 13 |
| **V1.1** | 2026-12-04 | due modelli di cunei in più: Fiamma Level Up Jumbo e Premium (sei in tutto) | `archivio/DonkeyLevel_V1.1.html` | 338.119 | 247 / 974 / 13 su 13 |
| **V1.2** | 2026-12-05 | neon rosso/arancione e «non è possibile mettere in piano»; icona per lo schermo intero in orizzontale; lingua italiano/inglese | `archivio/DonkeyLevel_V1.2.html` | 390.619 | 289 / 1.244 / 21 su 21 |
| **V1.3** | 2026-12-05 | domanda «a sinistra o a destra?» prima dell'orizzontale; ritorno verso la cabina; conferma prima di salvare la tolleranza, predefinita 0,7° | `archivio/DonkeyLevel_V1.3.html` | 399.937 | 305 / 1.359 / 26 su 26 |
| **V1.3.1** | 2026-12-05 | pulsante «Ti piace Ciuchino? Dillo ad un amico!» (versione di prova per l'aggiornamento dell'app installata) | `archivio/DonkeyLevel_V1.3.1.html` | 401.151 | 305 / 1.461 / 26 su 26 |
| **V1.3.2** | 2026-12-05 | «Ti piace Ciuchino Level?» apre due scelte: Dona con PayPal e Dillo ad un amico! | `archivio/DonkeyLevel_V1.3.2.html` | 402.771 | 305 / 1.605 / 26 su 26 (più 30 rotture a mano) |
| **V1.3.3 STABILE** | 2026-12-05 | nuovo link PayPal; popup dell'asino su iPhone e iPad | `archivio/DonkeyLevel_V1.3.3.html` | 560.461 | 333 / 1.636 / 38 su 38 (più 20 su 20 del popup) |
| **V1.4** | 2026-12-06 | il nome «Donkey Level» (in italiano, dentro l'app, «Ciuchino Level»); nient'altro | `archivio/DonkeyLevel_V1.4.html` | 560.763 | 333 / 1.290 su 1.639 (10 file su 15; più 24 dell'aggiornamento e 58 dell'intestazione) / 38 su 38 (le 20 del popup non rifatte) |
| **V1.5** | 2026-12-06 | il tema chiaro o scuro a scelta in Impostazioni; parte scuro | `archivio/DonkeyLevel_V1.5.html` | 563.694 | 344 / 1.845 (16 file, **tutta la serie**) / 48 su 48 (più 20 su 20 del popup, 20 su 20 del tema e 33 dell'aggiornamento) |
| **V1.6** | 2026-12-06 | la tolleranza conta davvero: rosso e cm «oltre il cuneo» per entrare nella tolleranza; in verde, cm in grigio per stare entro ±0,5° | **`DonkeyLevel_V1.6.html`** (e `release/index.html`) | 568.956 | 365 / 1.932 (17 file, **tutta la serie**) / 63 su 63 (più 20 su 20 del popup, 20 su 20 del tema e 40 dell'aggiornamento) |

Per la V1.3.3 le prove sono quelle **rifatte alla chiusura stabile**. Alla sua consegna (2026-12-05, 21:48) erano stati rilanciati solo i 332 controlli dei calcoli e i controlli del popup (nei documenti di allora «32»; sono 31: correzione in `PROJECT_STATE.md` §10, n. 34), su richiesta dell'utente (`PROJECT_STATE.md` §10, n. 34). La V1.3.3 consegnata e la V1.3.3 stabile sono **lo stesso file** (stessi byte, stessa impronta).

Per la V1.6 **è stata rifatta tutta la serie**: 365 controlli dei calcoli (344 + 21), 63 rotture del codice (48 + 15), 1.932 controlli nel browser in 17 file (78 sono del file nuovo `ui_test_ideal.py` e 7 in più sono in `ui_test_neon.py`; alla prima passata 6 controlli erano falliti per attese vecchie dei test e alla seconda 1 per un caso sul confine fra due piani, non per difetti dell'app: ho corretto i soli test e rifatto la serie da capo, e alla terza passata sono passati tutti), 20 su 20 rotture del popup e 20 su 20 del tema nel browser, 40 controlli dell'aggiornamento dalla V1.5, ricostruzione e impronte. Esiti, ambiente e limiti: `docs/verifiche/2026-12-06_V1.6.md`.

Per la V1.5 **è stata rifatta tutta la serie**: 344 controlli dei calcoli, 48 rotture del codice, 1.845 controlli nel browser in 16 file (206 sono nuovi, del tema; alla prima passata 3 controlli erano falliti perché tre test aspettavano ancora il vecchio ordine dei riquadri di Impostazioni, e rilanciati dopo la correzione passano), 20 rotture del popup e 20 rotture del tema nel browser, 33 controlli dell'aggiornamento dalla V1.4, ricostruzione e impronte. Esiti, ambiente e limiti: `docs/verifiche/2026-12-06_V1.5.md`.

Per la V1.4 **non** è stata rifatta tutta la serie: sono stati rilanciati i 1.290 controlli dei dieci file del browser che leggono i nomi, i 333 dei calcoli e le 38 rotture del codice, più due prove nuove (aggiornamento dalla V1.3.3 e misura dell'intestazione); **non** sono stati rilanciati altri cinque file del browser (349 controlli) né le 20 rotture del popup. Il confronto byte per byte con la V1.3.3 (`tools/verify-rename.mjs`) dice che il resto del codice è identico. Esiti e limiti: `docs/verifiche/2026-12-06_V1.4.md`.

## 2. Impronte complete (SHA-256)

Servono per controllare che un file sia proprio quello della versione. Sono le stesse di `SHA256SUMS.txt` (che le controlla tutte: `node tools/verify-release.mjs`, oppure `sha256sum -c SHA256SUMS.txt` dalla cartella principale).

| Versione | SHA-256 |
|---|---|
| V1.0 | `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1` |
| V1.1 | `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd` |
| V1.2 | `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59` |
| V1.3 | `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964` |
| V1.3.1 | `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6` |
| V1.3.2 | `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232` |
| **V1.3.3 STABILE** | `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e` |
| V1.4 | `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967` |
| V1.5 | `5f232a1828f992886b5beb198b96a42d98a086a0ad34b6eeac814a38745a6919` |
| **V1.6** | `7b7c1c6b07adab18e1f2bcb380ba938d947da7be59d37a8b23604ba1c4968bd2` |

Dalla V1.3.1 in poi il file ufficiale è identico, byte per byte, a `release/index.html` (il file che si pubblica). Per la V1.0 e la V1.1 l'impronta è quella del file consegnato; la V1.0 è la build interna 7 senza modifiche, e per questo il suo piè di pagina dice ancora «versione 7».

## 3. Nomi vecchi e nuovi

Il nome è cambiato tre volte. Con le prime due i **contenuti** dei file non sono cambiati (stessi byte, stesse impronte); la terza è la V1.4. Le voci più vecchie di `CHANGELOG.md` e `PROJECT_STATE.md` citano i nomi di allora.

| Quando | Nome del progetto | Nome dell'app sul telefono |
|---|---|---|
| fino al 2026-12-05 (V1.0 → V1.3.3 consegnata) | Ciuchino Level (il soprannome dato dall'utente) | Camper in Piano |
| 2026-12-05/06 (chiusura stabile della V1.3.3) | Ciuchino Camper Level (mai dentro l'app) | Camper in Piano (il pulsante diceva «Ti piace Ciuchino Level?») |
| dal 2026-12-06 (V1.4) | **Donkey Level** | **Ciuchino Level** in italiano · **Donkey Level** in inglese; icona e titolo della pagina: **Donkey Level** |

I nomi dei file e delle cartelle:

| Che cosa | Fino alla V1.3.3 consegnata | Chiusura stabile (2026-12-05/06) | Dalla V1.4 (la V1.5 e la V1.6 seguono lo stesso schema) |
|---|---|---|---|
| cartella | `CiuchinoLevel-V1.3.3/` | `CiuchinoCamperLevel-V1.3.3-STABILE/` | `DonkeyLevel-V1.4/`, poi `DonkeyLevel-V1.5/`, poi `DonkeyLevel-V1.6/` |
| ZIP del progetto | `Ciuchino-Level-V1.3.3.zip` | `Ciuchino-Camper-Level-V1.3.3-STABILE.zip` | `Donkey-Level-V1.4.zip`, poi `Donkey-Level-V1.5.zip`, poi `Donkey-Level-V1.6.zip` |
| ZIP per GitHub (7 file) | `Ciuchino-Level-V1.3.3-GitHub.zip` | non rifatto: i 7 file erano identici | non rifatto: i 7 file di `release/` sono dentro lo ZIP del progetto |
| file ufficiale | `CiuchinoLevel_V1.3.3.html` | `CiuchinoCamperLevel_V1.3.3.html` | `DonkeyLevel_V1.4.html`, poi `DonkeyLevel_V1.5.html`, poi `DonkeyLevel_V1.6.html` (la versione precedente va in `archivio/`, per esempio `archivio/DonkeyLevel_V1.3.3.html`) |
| versioni in `archivio/` | `archivio/CiuchinoLevel_V1.0.html` … `_V1.3.2.html` | `archivio/CiuchinoCamperLevel_V1.0.html` … `_V1.3.2.html` | `archivio/DonkeyLevel_V1.0.html` … `_V1.5.html` |
| immagine originale dell'icona | `ciuchino-level-originale.png` | `ciuchino-camper-level-originale.png` | `donkey-level-originale.png` |
| `package.json`, campo `name` | `ciuchino-level` | `ciuchino-camper-level` | `donkey-level` |
| cache del service worker | `camper-in-piano-v1.3.3` | (come prima) | `donkey-level-v1.4`, poi `donkey-level-v1.5`, poi `donkey-level-v1.6` (cambia a ogni versione) |

**Che cosa NON è stato rinominato nemmeno nella V1.4** (di proposito):
* i **nomi interni**: `camper-in-piano.v1` (la chiave con cui l'app salva piani e impostazioni nel telefono) e `camper-in-piano` (il campo `app` della copia di sicurezza). Cambiarli farebbe «perdere» i dati già salvati e non farebbe più ripristinare le copie di sicurezza vecchie. Il **nome della cache** invece cambia a ogni versione: il service worker nuovo cancella da solo le memorie con un altro nome, e il passaggio `camper-in-piano-v1.3.3` → `donkey-level-v1.4` fu provato (`tests/ui/upgrade_from_1_3_3.py`, che sta nella cartella della V1.4) e quello `donkey-level-v1.4` → `donkey-level-v1.5` anche (`tests/ui/upgrade_from_1_4.py`, che sta nella cartella della V1.5), e quello `donkey-level-v1.5` → `donkey-level-v1.6` pure (`tests/ui/upgrade_from_1_5.py`);
* l'indirizzo `SHARE_URL` (`https://tlprogames-blip.github.io/App_Livella_Pva_V2/`), che è quello del repository GitHub dell'utente: la rinomina del prodotto non lo cambia, e l'assistente non ha toccato né creato alcun repository;
* l'**identità dell'app installata**: `start_url` e `scope` restano `./` e il manifest non ha `id`, quindi il telefono la tratta come la stessa app (cambiano solo `name` e `short_name`, e il cambio arriva con l'aggiornamento dell'app installata: `PROJECT_STATE.md` §10, n. 38);
* le **schermate** in `docs/screenshots/` (mostrano ancora «Camper in Piano») e le voci vecchie di `CHANGELOG.md` e `PROJECT_STATE.md`, che dicono i nomi di allora.
Dettagli: `PROJECT_STATE.md` §10 n. 36–38 e §13 n. 16 (come si rinomina di nuovo, se un giorno servisse).

## 4. Una scheda per versione

### Prima della V1.0 (sette «build» interne)
Il lavoro è partito da una livella per camper per il Pixel 9 Pro XL e ha attraversato sette build, fino al congelamento della settima come V1.0. I file delle build intermedie non esistono più: restano la V1.0 e le note ricostruite in `CHANGELOG.md` («Storia precedente alla 1.0»). In breve: sensori del telefono con diagnosi; predisposizione ai sensori esterni (Bluetooth e USB); vista orizzontale a schermo fisso; raglio di conferma dopo 4 secondi di bolla verde; icona e installazione come app; modelli di cunei; cunei a 2 o 3.

### V1.0 — 2026-12-01 — primo rilascio
Congelamento della build 7, **senza cambiare il funzionamento** e rendendo il progetto indipendente dalla chat e dall'intelligenza artificiale con cui era stato scritto (codice, sorgenti, strumenti di costruzione, test e documenti dentro un'unica cartella). Funzioni: livella con bolla, beccheggio e rollio; consiglio per ruota (centimetri e gradino del cuneo) con banner «Solleva N ruote» / «Basta un cuneo» / «In piano»; piani di riferimento salvati; modelli di cunei; sensori del telefono, Bluetooth e USB; vista orizzontale; raglio di conferma; installazione come app. Prove: 235 / 961 / 13 su 13.

### V1.1 — 2026-12-04 — due modelli di cunei in più
Aggiunti **Fiamma Level Up Jumbo** (14 / 11 / 6 cm) e **Fiamma Level Up Premium**, dalle quote del prodotto in vendita; sei modelli in tutto. Prove: 247 / 974 / 13 su 13.

### V1.2 — 2026-12-05 — neon, lingua, schermo intero
Tre modifiche: (1) un'icona nella vista in verticale per passare allo schermo intero in orizzontale; (2) la **lingua** in Impostazioni (italiano e inglese, con tutta l'app tradotta); (3) il **neon**: con il camper in movimento, rosso lento se con i cunei scelti non si riesce a mettere in piano, arancione molto lento quando ci si avvicina a un piano migliorabile, spento in tolleranza; con il rosso l'app dice «Non è possibile mettere in piano». Il neon è stato prima mostrato come anteprima e approvato dall'utente. Prove: 289 / 1.244 / 21 su 21.

### V1.3 — 2026-12-05 — da che parte ruoti il telefono
Tre modifiche: (1) prima dello schermo intero in orizzontale l'app chiede se il telefono verrà ruotato a sinistra o a destra; (2) tornando in verticale la parte alta del telefono è di nuovo «verso la cabina»; (3) la tolleranza si salva solo dopo una conferma, e quella predefinita è **0,7°**. Prove: 305 / 1.359 / 26 su 26. Problemi noti della V1.3: `PROJECT_STATE.md` §10.

### V1.3.1 — 2026-12-05 — versione di prova per l'aggiornamento
Un solo pulsante in Impostazioni, «Ti piace Ciuchino? Dillo ad un amico!», che apre il menu «Condividi» di Android con il link dell'app. Scopo: provare se un'app già installata si aggiorna da sola. **Esito riferito dall'utente:** l'app installata si è aggiornata, ma ha dovuto chiuderla e riaprirla; dopo quanto tempo non è stato misurato e all'utente non interessa. Nessun codice di aggiornamento è stato aggiunto. Prove: 305 / 1.461 / 26 su 26.

### V1.3.2 — 2026-12-05 — «Ti piace Ciuchino Level?»
Il pulsante della V1.3.1 diventa «Ti piace Ciuchino Level?» e apre sotto di sé **due scelte** affiancate: «Dona con PayPal» (collegamento in un'altra scheda) a sinistra e «Dillo ad un amico!» (lo stesso menu «Condividi» di prima) a destra. Prove: 305 / 1.605 / 26 su 26, più 30 rotture fatte a mano (tutte rilevate).

### V1.3.3 — 2026-12-05 — nuovo link PayPal e popup dell'asino (STABILE)
Due modifiche: (1) il **link di «Dona con PayPal»** è quello nuovo dato dall'utente, copiato lettera per lettera (compreso il «beacoup» del titolo, che è nel link); (2) su **iPhone e iPad** all'avvio compare, a tutto schermo, l'immagine dell'asino con gli occhiali da sole («Sorry, I only work with Android!»); l'app resta ferma sotto (`inert`), il popup non si chiude, toccando l'asino si sente il raglio. Android non lo vede mai. L'anteprima si vede aprendo l'app con `#iphone` in fondo all'indirizzo. Alla consegna l'utente aveva chiesto di non fare altri test; la serie completa è stata fatta alla chiusura stabile.

### V1.3.3 stabile — 2026-12-05, 22:29 — chiusura e rinomina
Richiesta: «chiudiamo questa versione come stabile. Rinominiamo tutto il progetto Ciuchino Camper Level. creiamo uno zip dettagliato […]». **L'app è identica**; cambiano il nome del progetto e dei file, alcuni strumenti di prova (`tests/ui/mutate-ios.py` nuovo, 12 rotture in più in `tests/mutation-check.mjs`; le rotture di prova hanno fatto trovare due lacune nei test, chiuse con un controllo in più in `tests/test-platform.mjs` e due rafforzati in `tests/ui/ui_test_ios.py`) e i documenti (questo storico, `RIPARTIRE_QUI.md`, `docs/verifiche/`). Voce completa: `CHANGELOG.md`, «1.3.3 stabile».

### V1.4 — 2026-12-06 — il nome «Donkey Level»
Richiesta: «rinominiamo il prodotto, l'app e tutti i riferimenti anche dentro le schermate in Donkey Level. Quando tradotto in italiano dentro l'app si legge Ciuchino Level ma se settata in inglese Donkey level. se in qualche parte dell'applicativo non si può tradurre il nome mostrato sarà Donkey Level». Prima l'utente aveva chiesto «Ciuchino Camper Level» anche dentro l'app e ha poi cambiato idea dopo aver visto che era troppo lungo (con quel nome, in una bozza scartata, il titolo di 21 lettere andava a capo sotto i 412 pixel e spingeva giù le misure di circa 35 pixel). **Che cosa cambia:** l'intestazione («Ciuchino Level» / «Donkey Level»), il piè di pagina («Ciuchino Level · versione 1.4» / «Donkey Level · version 1.4»), il pulsante «Ti piace…?» in inglese («Like Donkey Level?»), il titolo del menu «Condividi» (ora nella lingua dell'app), il titolo della pagina e il nome dell'app installata («Donkey Level»), la cache del service worker (`donkey-level-v1.4`), e le prove che citano i nomi. **Che cosa non cambia:** nient'altro nell'app, come dimostra `tools/verify-rename.mjs` (la V1.3.3 più 12 sostituzioni dichiarate = la V1.4, byte per byte; icone identiche), né i nomi interni (§3). Voce completa: `CHANGELOG.md`, «1.4»; esiti delle prove: `docs/verifiche/2026-12-06_V1.4.md`.

### V1.5 — 2026-12-06 — il tema chiaro o scuro
Richiesta: «Mettiamo il toggle tema chiaro o scuro di default parte il tena scuro. Mettiamola sempre in impostazioni». **Che cosa cambia:** in Impostazioni c'è un riquadro nuovo **«Tema»** (fra «Lingua» e «Visualizzazione») con due scelte, **Scuro** e **Chiaro**; l'app **parte sempre scura**, anche con il telefono in tema chiaro; la scelta si salva con le altre impostazioni (`settings.theme`) e il primo disegno ha già il tema giusto (nessun lampo scuro); il tema **non segue più quello del telefono**, nemmeno se il telefono lo cambia con l'app aperta; «Ripristina impostazioni predefinite» e il ripristino di una copia di sicurezza **non** lo cambiano (come la lingua); la barra del browser segue il tema scelto; la schermata di avvio dell'app installata è scura (`#0D1310` nel manifest, che ha un colore solo). **I colori dei due temi sono quelli della V1.4** (letti e confrontati: 18 colori per tema). **Conseguenza da sapere:** chi ha il telefono in tema chiaro e aggiorna dalla V1.4 vede l'app scura, finché non sceglie «Chiaro». **Che cosa non cambia:** calcoli, sensori, neon, domande, «Dona con PayPal» e «Dillo ad un amico!», popup per iPhone e iPad, icone, nomi interni. Prove: 344 / 1.845 / 48 su 48, più 20 rotture del popup e 20 del tema nel browser e l'aggiornamento dalla V1.4 (33 controlli). Una trappola dei test, **non dell'app**, trovata e corretta: il programmino di prova che forzava il tema faceva perdere a caso i dati preparati dalle prove (raccontata nel `CHANGELOG.md`). Voce completa: `CHANGELOG.md`, «1.5»; esiti delle prove: `docs/verifiche/2026-12-06_V1.5.md`.

### V1.6 — 2026-12-06 — la tolleranza conta davvero
Richiesta: «Penso di avere trovato una logica errata, te la spiego. Se non è possibile mettere il camper in piano sappiamo che non indica nemmeno il numero di cunei necessari e il neon è rosso . Ma se aumento la tolleranza per definire che il camper è in piano non vedo avvicinarsi la possibilità di mostrare quanti cunei possono bastare... Anzi a volte si passa da rosso a verde senza vedere nemmeno arancione. […] Inoltre dovrebbe continuare a mostrare comunque quanti cunei sarebbero consigliati per arrivare ad una tolleranza bassa anche quando diventa ok. Magari rimane verde ma ancora consigliamo quanti cunei sarebbe meglio alzare.» **Che cosa cambia:** (1) i centimetri «oltre il cuneo» e il neon contano ora l'altezza che serve per **entrare nella tolleranza** (il suo bordo) e non per il centro perfetto: con i ±0,7° di serie il rosso comincia a 4,59° invece di 3,71° (Fiamma Level Up 4-7-10, camper 330 × 170 cm), con ±2° a 6,28°, e la fascia arancione resta larga (3,8–4,3°) invece di restringersi fino a 1,7°; (2) **restando verde**, se la tolleranza scelta è più larga di **±0,5°** (valore fisso, scelto dall'utente: prima aveva detto 0,7°, poi «Ci ho ripensato… quella da 0,5»), l'app mostra **in grigio** quali ruote alzare, e di quanto, per scendere entro ±0,5°: sulle ruote, in un elenco con il titolo «Per stare ancora meglio (±0,5°)» e in una seconda riga del banner; il banner resta «In piano» e il neon resta spento. **Che cosa non cambia:** il calcolo dei cunei che bastano (il consiglio normale punta ancora verso il centro), il margine del neon (15 cm), le soglie, i colori, il tema, i nomi interni, i sensori, il popup per iPhone e iPad. **Limiti:** (a) con una tolleranza larga il consiglio normale può proporre gradini più alti del necessario; (b) con la rampa continua e con i cunei molto distanziati (Premium 7-13-17 a ±0,7°) il consiglio in grigio compare di rado; (c) in vista orizzontale a schermo fisso l'elenco non c'è (restano i cm in grigio sulle ruote e la seconda riga del banner). Prove: 365 / 1.932 / 63 su 63, più 20 su 20 rotture del popup e 20 su 20 del tema nel browser e l'aggiornamento dalla V1.5 (40 controlli). Voce completa: `CHANGELOG.md`, «1.6»; esiti delle prove: `docs/verifiche/2026-12-06_V1.6.md`.

## 5. Che cosa non è mai stato provato (in sintesi)

* **Nessuna prova su telefoni veri fatta dall'assistente.** Tutte le prove sono simulazioni su Chrome del computer: sensori finti, schermi finti, dispositivi finti.
* **Il nome nuovo della V1.4 sul telefono vero non è stato visto**: né l'icona e il nome sul Pixel, né l'aggiornamento del nome di un'app già installata (secondo la documentazione di Chrome il controllo del manifest è al più ogni 24 ore e il cambio si applica con l'aggiornamento dell'app installata; non provato), né l'installazione con il nome nuovo.
* **Il tema chiaro e scuro sul telefono vero non è stato visto**: né come si vedono i due temi sul Pixel, né la schermata di avvio scura dell'app installata, né l'aggiornamento del manifest (che ora ha due colori diversi da prima) su un'app già installata.
* **La V1.6 sul telefono vero non è stata vista**: né come si legge il grigio del consiglio «per stare ancora meglio» al sole o sul monitor in cast, né il neon e i centimetri con un camper vero su un terreno accidentato, né se ±0,5° come soglia del consiglio è comoda in pratica; l'isteresi è provata con un simulatore che aggiunge un po' di rumore, non con i sensori veri.
* **Sulla V1.4 non fu rifatta tutta la serie lunga** (cinque file del browser e le 20 rotture del popup); **sulla V1.5 e sulla V1.6 sì, tutta**, ma sempre con simulazioni su un computer.
* **Il popup per iPhone e iPad non è mai stato visto su un iPhone o un iPad veri** (così dicono i documenti della V1.3.3): come Safari mostri l'immagine, il suono e la sfocatura è ipotesi (`PROJECT_STATE.md` §10, n. 32 e 35).
* **Il link PayPal nuovo non è stato provato dall'assistente**: l'utente ha detto di averlo provato (n. 33).
* **L'aggiornamento automatico dell'app installata** è stato osservato solo dall'utente, con la V1.3.1 (n. 28; esito in `CHANGELOG.md`, voce 1.3.2).
* **Il salvataggio dei piani** (fatto dal browser, legato al sito) non è stato provato con un cambio di indirizzo del sito (n. 37).

## 6. Dove sono le altre cose

| Cosa | Dove |
|---|---|
| Come riprendere il lavoro in una nuova chat | `RIPARTIRE_QUI.md` |
| Che cosa fa l'app, installazione, comandi | `README.md` |
| Struttura, modello matematico, decisioni, problemi noti, come fare le modifiche più probabili | `PROJECT_STATE.md` (§0 stato, §10 problemi, §11 decisioni, §12 prove, §13 «come si fa», §14 glossario) |
| Richieste dell'utente e novità di ogni versione | `CHANGELOG.md` |
| Ogni file del progetto, a che cosa serve | `FILES.md` |
| Esiti, ambiente e orari delle prove della V1.6 | `docs/verifiche/2026-12-06_V1.6.md` |
| Esiti, ambiente e orari delle prove della V1.5 | `docs/verifiche/2026-12-06_V1.5.md` |
| Esiti, ambiente e orari delle prove della V1.4 | `docs/verifiche/2026-12-06_V1.4.md` |
| Esiti, ambiente e orari delle prove della chiusura stabile della V1.3.3 | `docs/verifiche/2026-12-05_V1.3.3-stabile.md` |
| Impronte di tutti i file congelati | `SHA256SUMS.txt` |

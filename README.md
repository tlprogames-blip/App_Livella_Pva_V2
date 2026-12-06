# Donkey Level — V1.4

Livella per camper che dice **su quali ruote mettere i cunei e a che altezza**. È un'app web installabile (PWA) per Chrome su Android: usa i sensori del
telefono oppure un sensore IMU esterno (Bluetooth o USB). Funziona **senza server, senza account e senza rete** (la rete serve solo per aprirla la prima volta).
Il prodotto e il progetto si chiamano **«Donkey Level»**. Dentro l'app, con la lingua italiana si legge **«Ciuchino Level»** e con l'inglese **«Donkey Level»**; dove il nome non si può tradurre (il nome dell'app installata sul telefono e il titolo della pagina nella scheda del browser) è **«Donkey Level»**. L'asinello con una livella è la sua icona.
I nomi di prima — fino alla V1.3.3 l'app si chiamava «Camper in Piano» sul telefono; il progetto «Ciuchino Level» e, per un giorno, «Ciuchino Camper Level» — sono nella tabella di `STORICO_VERSIONI.md` (§3).

---

## ★ V1.4: il nuovo nome «Donkey Level» (2026-12-06)

L'utente ha chiesto di rinominare «il prodotto, l'app e tutti i riferimenti anche dentro le schermate» in **Donkey Level**: **in italiano, dentro l'app, si legge «Ciuchino Level»**, in inglese «Donkey Level», e dove il nome non si può tradurre «Donkey Level». La V1.4 è la **V1.3.3 stabile con soltanto i nomi cambiati**:

| Dove | V1.3.3 | V1.4 |
|---|---|---|
| Intestazione in alto nell'app | Camper in Piano | **Ciuchino Level** (italiano) · **Donkey Level** (inglese) |
| Piè di pagina | Camper in Piano · versione 1.3.3 · … | **Ciuchino Level · versione 1.4 · …** (italiano) · **Donkey Level · version 1.4 · …** (inglese) |
| Pulsante in fondo a Impostazioni | Ti piace Ciuchino Level? / Like Ciuchino Level? | Ti piace Ciuchino Level? / **Like Donkey Level?** |
| Titolo del menu «Condividi» | «Ciuchino Level» in tutte e due le lingue | nella lingua dell'app: **Ciuchino Level** / **Donkey Level** |
| Titolo della pagina (scheda del browser) | Camper in Piano | **Donkey Level** (non si traduce) |
| Nome dell'app installata (manifest: `name` e `short_name`) | Camper in Piano · In Piano | **Donkey Level** (non si traduce) |
| Nome della cache del service worker | `camper-in-piano-v1.3.3` | `donkey-level-v1.4` |

* **Niente altro è cambiato, e c'è la prova.** `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3` prende il file della V1.3.3, applica le **12 sostituzioni** della tabella (scritte a mano nello strumento: ognuna deve comparire esattamente il numero di volte dichiarato) e vuole il **file della V1.4 identico, byte per byte**; lo stesso per manifest e service worker, e le quattro icone devono essere identiche. Quindi calcoli, sensori, schermate, stili, suono e immagini sono quelli già provati a fondo sulla V1.3.3.
* **I nomi interni non si cambiano e non sono stati cambiati:** `camper-in-piano.v1` (dove l'app salva piani e impostazioni nel telefono) e `camper-in-piano` (campo `app` della copia di sicurezza). Cambiarli farebbe «perdere» i dati già salvati e non farebbe più ripristinare le copie vecchie. Il nome della **cache** cambia a ogni versione, di proposito, e il service worker cancella da solo le memorie con un altro nome: anche il cambio del prefisso (`camper-in-piano-` → `donkey-level-`) è sicuro, ed è stato provato (la prova di aggiornamento, sotto).
* **Chi ha già l'app installata** vede il nome nuovo dell'icona **in ritardo**, e non è provato quanto: secondo la documentazione di Chrome il browser controlla il manifest al più una volta ogni 24 ore e applica un cambio di nome all'aggiornamento dell'app installata (di norma a app chiusa, con il telefono in carica e in Wi-Fi). Dentro l'app il nome nuovo si vede già alla seconda apertura dopo la pubblicazione; con una **nuova installazione** l'icona ha subito il nome nuovo. L'indirizzo dell'app (`SHARE_URL`) e l'identità dell'app installata (`start_url` e `scope` `./`, nessun `id`) non cambiano.
* **Prove rifatte sulla V1.4** (comandi, esiti e orari: `docs/verifiche/2026-12-06_V1.4.md`): il confronto con la V1.3.3 qui sopra, le 32 impronte, la ricostruzione dai sorgenti, le 5 immagini rigenerate, la sintassi, **333 controlli dei calcoli**, **38 rotture di prova su 38**, **1.290 controlli nel browser** in 10 file (quelli che leggono i nomi: lingue, installazione, condivisione, il pulsante «Ti piace…?», schermate, vista orizzontale, piani e impostazioni, popup dell'asino, uso senza rete e in una sottocartella) e due prove nuove: **l'aggiornamento dalla V1.3.3 con dati già salvati** (24 controlli) e **la misura dell'intestazione** (58 controlli: con il nome nuovo non è mai più alta di prima).
* **Prove NON rifatte sulla V1.4:** i cinque file del browser che non leggono i nomi (`ui_test_ext`, `ui_test_bray`, `ui_test_neon`, `ui_test_golandscape`, `ui_test_v13`: 349 controlli) e le 20 rotture del popup (`tests/ui/mutate-ios.py`). La serie lunga (circa 18 + 7 minuti) non è stata rifatta: l'utente aveva chiesto «riesci a farlo senza rifare test?» e, per la V1.3.3, «non fare altri test (sarebbero inutili e lenti)»; la scelta di quali prove saltare è dell'assistente, e il confronto qui sopra dice che il codice è lo stesso. **Per questo la V1.4 non è dichiarata «stabile»**: la versione provata fino in fondo resta la V1.3.3 (`Ciuchino-Camper-Level-V1.3.3-STABILE.zip`). Per dichiarare stabile anche la V1.4 basta lanciare la serie completa (`RIPARTIRE_QUI.md`, §5).
* **Mai provato su un telefono vero:** come si vedono il nome e l'icona sul Pixel, l'aggiornamento del nome di un'app già installata e l'installazione con il nome nuovo. Le prove sono simulazioni su un computer (vedi «Stato onesto»).
* Le **schermate** in `docs/screenshots/` sono quelle della V1.3.3 e mostrano ancora «Camper in Piano» in alto: non sono state rifatte.
* **Per riprendere il lavoro in una nuova chat:** aprire `RIPARTIRE_QUI.md`. La storia di tutte le versioni, con impronte e nomi vecchi e nuovi, è in `STORICO_VERSIONI.md`.

---

## ★ La versione ufficiale V1.4

> ### `DonkeyLevel_V1.4.html`
> App completa in **un solo file** (560.763 byte) · SHA-256 `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967`

* È identica, byte per byte, a `release/index.html`. È la V1.3.3 con i nomi nuovi (vedi sopra: 560.763 byte contro 560.461). Le **due novità della V1.3.3**, ancora tutte lì, sono: (1) il pulsante **«Dona con PayPal»** ha il **link nuovo** dato dall'utente (titolo della donazione in cinque lingue: «Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!»); (2) **su iPhone e iPad, all'avvio, compare l'asino con gli occhiali da sole** («Sorry, I only work with Android!»): toccandolo si sente il raglio, e l'app resta visibile sotto, scurita, ma **non si può usare**.
  Il popup riconosce iPhone, iPod e iPad dall'user agent (anche l'iPad recente, che si presenta come un Mac, dal suo schermo a tocco); **Android non lo vede mai**. Non si chiude (nessun pulsante, Esc o tocco fuori) e ricompare a ogni apertura. Per **vederlo da Android o dal computer** basta aprire l'app con **`#iphone`** in fondo all'indirizzo (un'anteprima in più, non richiesta). L'immagine dell'asino è ridotta (720 px, 115 KB; l'originale è in `src/assets/originali/`) e si decodifica solo quando il popup compare: il file dell'app passa da 402.771 a 560.461 byte.
  Il link di PayPal è quello scritto dall'utente, lettera per lettera (anche «beacoup», che in francese si scrive «beaucoup»: non l'ho corretto perché è dentro il link). Sta nell'HTML (`#donateBtn`).
  Tutto il resto è come nella V1.3.2: il calcolo, il neon, i sensori, le due domande, le due scelte «Dona con PayPal» e «Dillo ad un amico!» e la tolleranza predefinita 0,7° non sono stati toccati. Nella V1.3.3 cambiarono solo il piè di pagina («versione 1.3.3») e il nome della cache del service worker (`camper-in-piano-v1.3.3`); nella V1.4 cambiano soltanto i nomi (sopra).
* **L'aggiornamento della V1.3.1 ha funzionato** (riferito dall'utente): l'app installata sul telefono si è aggiornata, ma per vederlo ha dovuto chiuderla; i tempi non sono stati misurati e non gli interessano. Per questo né la V1.3.3 né la V1.4 **aggiungono alcun codice di aggiornamento** (vedi «Aggiornare una versione già pubblicata»). Rispetto alla V1.3.3 cambiano `index.html`, `sw.js` e `manifest.webmanifest` (solo nei nomi): le quattro icone sono identiche.
* La **V1.3.3** (stabile), la **V1.3.2**, la **V1.3.1**, la **V1.3**, la **V1.2**, la **V1.1** e la **V1.0** sono conservate intatte in `archivio/` (V1.3.3: 560.461 byte, SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`; V1.3.2: 402.771 byte, SHA-256 `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232`; V1.3.1: 401.151 byte, SHA-256 `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6`; V1.3: 399.937 byte, SHA-256 `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964`; V1.2: 390.619 byte, SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`; V1.1: 338.119 byte, SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`; V1.0: 337.656 byte, SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`). I file hanno il **nome nuovo** (`archivio/DonkeyLevel_V1.0.html` … `_V1.3.3.html`; prima `CiuchinoCamperLevel_…` e, ancora prima, `CiuchinoLevel_…`): il contenuto e le impronte sono gli stessi.
* Per **installarla come app** e usarla senza rete servono anche gli altri 6 file di `release/` (service worker, manifest, 4 icone): vedi sotto. **Per aggiornare una app già pubblicata non basta sostituire l'HTML**: vedi «Aggiornare una versione già pubblicata».
* Per controllare che nulla sia stato modificato: `node tools/verify-release.mjs` (le 32 impronte); per controllare che la V1.4 differisca dalla V1.3.3 solo nei nomi: `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3`.

> **Che cosa è stato provato della V1.4 e che cosa no.** Provato (sempre con simulazioni su un computer): che sia la V1.3.3 con i soli nomi cambiati (confronto byte per byte); l'aggiornamento dalla V1.3.3 con piani e impostazioni già salvati (restano, la vecchia memoria sparisce, senza rete funziona); che una copia di sicurezza della V1.3.3 si ripristini; che l'intestazione e il pulsante «Ti piace…?» ci stiano nello schermo in italiano e in inglese senza allungarsi; e i 1.290 controlli del browser elencati sopra. **Non provato:** la serie completa del browser e le rotture del popup (non rifatte); e **qualunque cosa su un telefono vero** — il nome sull'icona, il suo aggiornamento dove l'app è già installata (si fonda sulla documentazione di Chrome), l'installazione con il nome nuovo.
>
> **Stato onesto della V1.4** (eredita tutto ciò che valeva per la V1.3.3). Tutte le prove sono simulazioni su un computer (sensori finti, Bluetooth e USB finti, schermo intero e blocco della rotazione finti, menu «Condividi», appunti e pagina PayPal finti, e un Chromium che si finge iPhone o iPad). Le prime versioni sono state usate dall'utente sul suo Pixel 9 Pro XL;
> le ultime modifiche (modelli di cunei, 2 o 3 cunei, un cuneo solo, neon, icona, inglese, le due domande della V1.3, il pulsante «Condividi» della V1.3.1, le due scelte «Dona con PayPal» e «Dillo ad un amico!» della V1.3.2 e ora **il popup dell'asino per iPhone e iPad**) **non sono ancora state provate sul telefono né sul camper**, e il parser del sensore WitMotion non è mai stato provato con un sensore vero.
> **Di «Dillo ad un amico!» si è provato solo che l'app chieda il menu con il link giusto** (con un menu e degli appunti finti), non che WhatsApp o un'altra app lo riceva né come lo mostri Android; il messaggio di ripiego («Link copiato.») non si cancella se si cambia lingua subito dopo.
> **Il popup dell'asino non è mai stato visto su un iPhone o un iPad veri.** Si è provato, con un Chromium che si finge iPhone e iPad, che compaia, che l'app sotto resti ferma e che un tocco sull'asino faccia partire il raglio; **non si sa** come lo mostri Safari, se il raglio si senta con l'interruttore del silenzioso e con il volume basso, né come si comporti nell'app aggiunta alla schermata Home. Su Android e sul computer non compare (provato con un Pixel, un Mac e un Windows finti).
> **Il nuovo link di «Dona con PayPal» non è stato provato da me**: l'utente ha chiesto di non fare altri test e ha detto di averlo già provato lui. Ho solo controllato, senza rete, che nel codice sia uguale, lettera per lettera, a quello del suo messaggio; **PayPal non è mai stato contattato**. «Merci beacoup» nel titolo e «whit» (per «with») nell'immagine dell'asino sono scritti come me li ha dati l'utente: non li ho corretti.
> **Le prove lunghe sono state rifatte sulla V1.3.3 alla chiusura stabile** (2026-12-05/06; alla consegna della V1.3.3 non lo erano, su richiesta dell'utente): 333 controlli dei calcoli, 38 rotture di prova del codice (26 più 12 del popup), 1.636 controlli nel browser in 15 file, 20 rotture del popup nel browser, ricostruzione, impronte e icone rigenerate; poi tutta la serie di nuovo su un'estrazione pulita dello ZIP. Esiti in `docs/verifiche/2026-12-05_V1.3.3-stabile.md` e nel `CHANGELOG.md` (voce «1.3.3 stabile»).
> Restano **simulazioni su un computer**: né il popup né il link PayPal sono stati provati da me su un telefono (il link lo ha provato l'utente).
> **L'aggiornamento della V1.3.1 ha funzionato** (l'app installata si è aggiornata dopo averla chiusa, come riferito dall'utente; tempi non misurati): la V1.3.2, la V1.3.3 e la V1.4 non aggiungono alcun codice di aggiornamento.
> **L'app si fida della risposta «A sinistra / A destra»**: non controlla da che parte il telefono è davvero girato, e il blocco della rotazione resta generico («orizzontale»). **Le interpretazioni della richiesta** (la domanda solo con il telefono come sensore; Annulla = nessun cambio; il ritorno a «Cabina» a ogni rientro in verticale; la conferma della tolleranza dopo 0,35 s; il passaggio da 0,6° a 0,7° per chi aveva il vecchio predefinito)
> sono scritte nel `CHANGELOG.md` e si cambiano con una riga; le soglie del neon e l'inglese (non riletto da una persona di madrelingua) restano da confermare con l'uso.
> Le altezze dei due modelli aggiunti nella V1.1 sono lette da un disegno quotato, non misurate sui cunei. Con la tolleranza di prima (0,6°) il Fiamma Level Up Premium poteva non arrivare in piano su circa 1 terreno simulato su 70 (i cunei «rimbalzano» fra davanti e dietro): **con il nuovo predefinito 0,7° il problema non tocca più nessuno dei sei modelli, ma ricompare con tolleranze più strette.** L'elenco completo dei limiti è in [`PROJECT_STATE.md`](PROJECT_STATE.md), §10.

---

## Cosa c'è in questa cartella

```
DonkeyLevel-V1.4/
├── DonkeyLevel_V1.4.html     ← FILE UFFICIALE V1.4 (l'app in un solo file)
├── RIPARTIRE_QUI.md          ← da aprire per primo in una nuova chat: che cosa leggere, quali comandi lanciare, che cosa non toccare
├── README.md                 ← questo file: installare, usare, sviluppare
├── STORICO_VERSIONI.md       ← tutte le versioni (V1.0 → V1.4): date, file, impronte, novità, prove, nomi vecchi e nuovi
├── PROJECT_STATE.md          ← stato del progetto: architettura, modello matematico, decisioni, problemi noti
├── CHANGELOG.md              ← registro delle versioni (V1.4, V1.3.3 stabile, V1.3.3, V1.3.2, V1.3.1, V1.3, V1.2, V1.1, V1.0 e storia precedente)
├── FILES.md                  ← elenco di tutti i file e di tutte le risorse necessarie
├── SHA256SUMS.txt            ← impronte SHA-256 dei file congelati
├── package.json              ← comandi di comodo (npm run …); non ha dipendenze
├── archivio/                 ← la V1.0, la V1.1, la V1.2, la V1.3, la V1.3.1, la V1.3.2 e la V1.3.3 (stabile) ufficiali (un solo file ciascuna), intatte, per confronto
├── release/                  ← pacchetto PWA da pubblicare, 7 file — CONGELATO, non si modifica
├── src/                      ← sorgenti da cui si ricostruisce release/ (template, service worker, manifest, icone, caratteri, raglio, immagine dell'asino)
├── tools/                    ← build, verifica, prova della rinomina, studio statistico, generatori di icone e dell'immagine dell'asino
├── tests/                    ← test dei calcoli (Node) e test nel browser (Python + Playwright); più due prove a parte della V1.4 (aggiornamento, intestazione)
└── docs/                     ← screenshots/ (14 schermate di simulazione su computer, della V1.3.3 e precedenti) e verifiche/ (esiti delle prove: chiusura stabile della V1.3.3 e V1.4)
```

![Neon rosso: non è possibile mettere in piano](docs/screenshots/06-neon-rosso.png)
![Neon arancione: si può migliorare](docs/screenshots/07-neon-arancione.png)
![In inglese](docs/screenshots/08-inglese.png)
![Icona per lo schermo intero in orizzontale](docs/screenshots/09-icona-orizzontale.png)
![Da che parte ruoti il telefono?](docs/screenshots/10-domanda-lato-rotazione.png)
![Salvare la nuova tolleranza?](docs/screenshots/11-domanda-tolleranza.png)
![Il pulsante «Condividi» della V1.3.1 in Impostazioni](docs/screenshots/12-pulsante-condividi.png)
![Le due scelte: Dona con PayPal e Dillo ad un amico!](docs/screenshots/13-scelte-dona-e-condividi.png)
![Il popup dell'asino su iPhone e iPad](docs/screenshots/14-popup-asino-iphone.png)

*(Schermate di simulazione su un computer: `06…` e `07…` il neon, `08…` l'app in inglese e `09…` l'icona in alto a destra del disegno, fatte con la V1.2; `10…` la domanda sul lato di rotazione e `11…` la conferma della tolleranza, fatte con la V1.3 (la tolleranza predefinita si vede: ±0,7°); `12…` il pulsante «Condividi» in fondo a Impostazioni, fatta con la V1.3.1 (com'era allora, con il vecchio testo); `13…` le due scelte aperte, «Dona con PayPal» a sinistra e «Dillo ad un amico!» a destra, fatta con la V1.3.2; `14…` il popup dell'asino su iPhone e iPad, fatta con la V1.3.3 (un Chromium che si finge iPhone: l'app si vede scurita e sfocata sotto). In `docs/screenshots/` ci sono anche `01…`–`05…`, fatte con la V1.0 e non rifatte:
le ruote da alzare, la vista orizzontale e le impostazioni dei cunei, senza neon né icona. **Sono tutte precedenti alla V1.4 e mostrano ancora il nome di prima, «Camper in Piano», in alto: non sono state rifatte.**)*

---

## Installare e usare

**Serve:** Chrome su Android e un indirizzo **https**. Chrome non dà i sensori di movimento alle pagine aperte da file o da indirizzi senza https. **Su iPhone e iPad l'app non si usa** (dalla V1.3.3 compare l'asino con gli occhiali da sole e basta).

1. **Pubblica** i **7 file di `release/`** (già estratti, tutti nella *stessa cartella*) su un sito https: il tuo hosting oppure GitHub Pages.
   I file sono: `index.html`, `sw.js`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `icon-maskable-192.png`, `icon-maskable-512.png`.
   Questo progetto non contiene alcuna configurazione di hosting e non ha pubblicato nulla: è una scelta di chi lo possiede. Funziona anche in una sottocartella (percorsi relativi).
2. **Apri** l'indirizzo con Chrome sul telefono → menu ⋮ → **Installa app**. Se si apre come una normale pagina internet invece che a schermo intero, apri Impostazioni › *Installa come app*: il pannello dice quale file manca o che cosa non va.
3. **Impostazioni:** lingua (italiano o inglese), passo e carreggiata del camper (cm), modello dei cunei (o gradino e altezza massima a mano), quanti cunei hai (2 o 3), tolleranza (parte da 0,7°; quando sposti il cursore l'app chiede se salvare), e come è rivolta la parte alta del telefono. In fondo, il pulsante **«Ti piace Ciuchino Level?»** (in inglese «Like Donkey Level?») apre due scelte: **«Dona con PayPal»** (a sinistra, apre la pagina di donazione) e **«Dillo ad un amico!»** (a destra, manda il link dell'app con il menu «Condividi» del telefono).
4. **Piani › Memorizza piano:** con il camper già **in piano** (controllato con una livella a bolla) e il telefono appoggiato nel posto che userai di solito. Servono 5 secondi.
5. **Livella:** l'app mostra beccheggio e rollio e dice quali ruote alzare («Solleva 2 ruote», «Basta un cuneo»…), con una luce **arancione** lenta dietro il camper. Sali sui cunei, l'app rilegge, e quando è verde sei in piano (la luce si spegne).
   Se i cunei che hai scelto non bastano, la luce è **rossa** e l'app dice «**Non è possibile mettere in piano**»: cerca un punto meno inclinato.

Facoltativi, in Impostazioni: bip e vibrazione, **raglio dopo 4 secondi di bolla verde**, vista **orizzontale a schermo fisso** (per un monitor in cast: da Impostazioni, oppure con l'**icona** in alto a destra del disegno quando il telefono è in verticale: l'app chiede prima **da che parte ruoti il telefono** e, tornando in verticale, rimette la parte alta verso la cabina), schermo sempre acceso, sensore esterno.
Senza sensori si può provare tutto con «Simulazione».

Sensore esterno (Bluetooth o USB): vedi [`PROJECT_STATE.md`](PROJECT_STATE.md) §6–7. Via USB serve un cavo OTG.

### Aggiornare una versione già pubblicata

Non basta sostituire il solo `index.html`: il telefono usa il **service worker** (`sw.js`), che cambia a ogni versione (il nome della sua cache dice `v1.4`). Carica **tutti e 7 i file di `release/`** sopra quelli vecchi, con gli stessi nomi (dalla V1.3.3 alla V1.4 cambiano `index.html`, `sw.js` e `manifest.webmanifest`: le icone sono identiche, ma ricaricarle non fa danni).
Apri l'app: la prima volta scarica la versione nuova, **alla seconda apertura** la vedi (il piè di pagina dice «versione 1.4»). Piani e impostazioni salvati restano sul telefono.
Questi tempi sono quelli **previsti** dal codice e dalla documentazione (GitHub Pages può impiegare una decina di minuti a pubblicare e altri 10 a smettere di servire i file vecchi; l'app va chiusa e riaperta, non solo rimessa in primo piano). **Dalla V1.3.3 alla V1.4** (prova `tests/ui/upgrade_from_1_3_3.py`, su un server locale con un service worker vero): alla prima apertura dopo la pubblicazione si vede ancora la V1.3.3 mentre il service worker nuovo prende il posto del vecchio e cancella la memoria `camper-in-piano-v1.3.3` (resta solo `donkey-level-v1.4`; nella prova la memoria è cambiata già con quella prima apertura); alla riapertura dopo si legge «Ciuchino Level» e «versione 1.4». **Piani e impostazioni salvati restano** (il testo salvato nel telefono è identico a prima), l'app si apre anche senza rete, e una copia di sicurezza fatta con la V1.3.3 si ripristina nella V1.4. Il **nome dell'icona** sul telefono cambia più tardi, quando Chrome aggiorna l'app installata (vedi sopra). **Con la V1.3.1 l'utente ha provato**: l'app installata sul suo telefono si è aggiornata, ma ha dovuto **chiuderla** per vedere la versione nuova; dopo quanto tempo non è stato misurato e non gli interessa («ci sta che l'aggiornamento dei sistemi sia anche ritardato di diverso tempo»).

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
| `node tests/run-all.mjs` | **333 controlli** (332 alla consegna della V1.3.3, uno in più alla chiusura stabile: §10, n. 34 di `PROJECT_STATE.md`) sui calcoli: assi, piano memorizzato, angoli, ruote e cunei, arrotondamento, modelli, parser dei sensori, raglio, installazione, neon, traduzioni, impostazioni, riconoscimento di iPhone e iPad (pochi secondi) |
| `node tests/mutation-check.mjs` | rompe di proposito 38 punti del codice in una copia (26 fino alla V1.3.2, **12 nuovi** per il riconoscimento di iPhone e iPad e il popup) e verifica che i test se ne accorgano |
| `python3 tests/ui/run-ui.py` | **1.639 controlli nel browser** in 15 file (i 1.636 della V1.3.3 + 3 nuovi di `ui_test_lang.py` per il nome nuovo; alla consegna della V1.3.3 era scritto 1.637 per un conteggio sbagliato di uno, `PROJECT_STATE.md` §10, n. 34), con sensori finti (circa 18 minuti per tutti, 20 secondi per `ui_test_ios.py`); **sulla V1.4 ne sono stati eseguiti 1.290 in 10 file, non i 349 degli altri cinque** (`docs/verifiche/2026-12-06_V1.4.md`); salva le schermate in `tests/ui/_out/` |
| `python3 tests/ui/mutate-ios.py` | **(nuovo)** rompe di proposito 20 punti del popup dell'asino in una copia (velo, app ferma, popup che non si chiude, raglio, misure, riconoscimento) e verifica che `ui_test_ios.py` fallisca **per il motivo giusto** (circa 10 minuti; **non rifatto sulla V1.4**) |
| `node tools/build.mjs` | costruisce l'app dai sorgenti di `src/` in `build/` |
| `node tools/build.mjs --check` | ricostruisce in memoria e confronta, byte per byte, con `release/` |
| `node tools/verify-release.mjs` | controlla le impronte di `SHA256SUMS.txt` (32 file) e che il file ufficiale sia uguale a `release/index.html` |
| `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3` | **(nuovo)** prende la V1.3.3 (`archivio/DonkeyLevel_V1.3.3.html`), applica le 12 sostituzioni di nome dichiarate e vuole la V1.4 identica byte per byte; con la cartella `release/` della V1.3.3 controlla anche manifest, service worker e le 4 icone |
| `python3 tests/ui/upgrade_from_1_3_3.py CARTELLA_release_della_V1.3.3` | **(nuovo)** l'aggiornamento dalla V1.3.3 alla V1.4 su un server locale con dati già salvati (24 controlli, circa 1 minuto); non fa parte di `run-ui.py` |
| `python3 tests/ui/layout_rename_check.py` | **(nuovo)** intestazione e pulsante «Ti piace…?» in italiano e in inglese, V1.3.3 contro V1.4 (58 controlli, circa 1 minuto); non fa parte di `run-ui.py` |
| `node tools/study-advice.mjs` | statistiche sui consigli dei cunei su terreni casuali simulati |

**Come è fatta.** Un solo file HTML: `src/template.html` (CSS, HTML e un solo `<script>`), con quattro segnaposto (caratteri, favicon, raglio, immagine dell'asino) che la build incorpora in base64.
La logica di calcolo sta in blocchi delimitati da marcatori (`CORE`, `PARSERS`, `BRAY`, `PWA`, dalla V1.2 `I18N`, il dizionario inglese, dalla V1.3 `SETTINGS`, i valori predefiniti e il passaggio dei dati, e dalla V1.3.3 `PLATFORM`, il riconoscimento di iPhone e iPad) che i test estraggono e provano senza browser. Dettagli in [`PROJECT_STATE.md`](PROJECT_STATE.md) §2.

**Per cambiare qualcosa** (una versione consegnata non si tocca: ogni modifica fa una nuova versione; per aggiungere un modello di cunei basta una riga in `WEDGE_PRESETS`, per un testo nuovo `t('testo italiano')` più una voce in `EN`, per cambiare le soglie del neon due costanti, per cambiare il link di «Dillo ad un amico!» la costante `SHARE_URL` (e `LINK` in `ui_test_share.py`), per cambiare il link della donazione l'`href` di `#donateBtn` (e `DONATE` in `ui_test_support.py`), per cambiare l'immagine dell'asino `tools/make_donkey.py`, per cambiare la tolleranza predefinita `DEFAULTS.tol` nel blocco `SETTINGS` (e, se i dati già salvati devono seguirla, `OLD_TOL` e `DATA_VER`): vedi `PROJECT_STATE.md` §4 e §13):
1. modifica `src/template.html` (o gli altri file di `src/`), una modifica piccola per volta;
2. `node tools/build.mjs` e prova l'app da `build/` servita in https o da `localhost`;
3. lancia i test (tabella sopra) e, se hai cambiato le costanti del calcolo, `node tools/study-advice.mjs`;
4. per pubblicare: aggiorna il numero di versione nel piè di pagina, il nome della cache in `src/pwa/sw.js` (senza, i telefoni restano sulla versione vecchia), `package.json`, `CHANGELOG.md` e `SHA256SUMS.txt`. I nomi interni (`camper-in-piano.v1` e il campo `app` della copia di sicurezza) **non si rinominano** (`PROJECT_STATE.md` §0).

I test leggono `release/index.html`: per provare una versione nuova copia lì la build, oppure cambia il percorso nei test.

---

## Documenti

* [`RIPARTIRE_QUI.md`](RIPARTIRE_QUI.md) — **da aprire per primo** in una nuova chat: l'ordine di lettura, i comandi di controllo con l'esito atteso, che cosa non toccare, i patti di lavoro con l'utente, le idee aperte e un testo pronto da incollare.
* [`STORICO_VERSIONI.md`](STORICO_VERSIONI.md) — tutte le versioni dalla V1.0 alla V1.4: date, file ufficiali (nome di allora e di oggi), impronte, novità, prove, e la tabella dei nomi (Camper in Piano → Ciuchino Level → Ciuchino Camper Level → Donkey Level).
* [`PROJECT_STATE.md`](PROJECT_STATE.md) — **da leggere subito dopo** se si riprende il progetto: obiettivo, architettura, modello matematico, quattro appoggi e cunei, calibrazione, sensori, BLE/USB,
  stabilizzazione, funzioni implementate, **problemi noti**, **decisioni da non cambiare**, test.
* [`CHANGELOG.md`](CHANGELOG.md) — la voce «1.4» (il nome nuovo), poi «1.3.3 stabile» (chiusura e rinomina del progetto), le versioni 1.3.3, 1.3.2, 1.3.1, 1.3, 1.2, 1.1 e 1.0 e la storia che le ha precedute.
* [`FILES.md`](FILES.md) — ogni file del progetto e ogni risorsa necessaria per eseguirlo.
* [`docs/verifiche/2026-12-06_V1.4.md`](docs/verifiche/2026-12-06_V1.4.md) — gli esiti delle prove della V1.4: il confronto con la V1.3.3, i controlli rifatti e quelli **non** rifatti, l'aggiornamento, l'intestazione.
* [`docs/verifiche/2026-12-05_V1.3.3-stabile.md`](docs/verifiche/2026-12-05_V1.3.3-stabile.md) — gli esiti delle prove fatte per la chiusura stabile della V1.3.3: comandi, ambiente, risultati, date.

## Diritti e licenze

* **Caratteri** Barlow e Barlow Condensed: SIL Open Font License 1.1 (testi in `src/fonts/`).
* **Raglio** (`src/assets/raglio_originale.mp3`) e **immagine dell'icona** (`src/assets/originali/donkey-level-originale.png`): forniti dall'utente, che ne detiene i diritti.
* **Immagine dell'asino con gli occhiali da sole** (`src/assets/originali/ciuchino-sceglie-android-originale.png` e la copia ridotta `src/assets/ciuchino-android.webp`): fornita dall'utente (file «Ciuchino_sceglie_Android.png»), come le altre immagini del progetto.
* **Codice dell'app e dei test:** nessuna licenza è stata scelta (`package.json`: `UNLICENSED`); decide l'autore del progetto.

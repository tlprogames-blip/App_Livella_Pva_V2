# Donkey Level — V1.6

Livella per camper che dice **su quali ruote mettere i cunei e a che altezza**. È un'app web installabile (PWA) per Chrome su Android: usa i sensori del
telefono oppure un sensore IMU esterno (Bluetooth o USB). Funziona **senza server, senza account e senza rete** (la rete serve solo per aprirla la prima volta).
Il prodotto e il progetto si chiamano **«Donkey Level»**. Dentro l'app, con la lingua italiana si legge **«Ciuchino Level»** e con l'inglese **«Donkey Level»**; dove il nome non si può tradurre (il nome dell'app installata sul telefono e il titolo della pagina nella scheda del browser) è **«Donkey Level»**. L'asinello con una livella è la sua icona.
I nomi di prima — fino alla V1.3.3 l'app si chiamava «Camper in Piano» sul telefono; il progetto «Ciuchino Level» e, per un giorno, «Ciuchino Camper Level» — sono nella tabella di `STORICO_VERSIONI.md` (§3).

---

## ★ V1.6: la tolleranza conta davvero (2026-12-06)

L'utente ha scritto: «Penso di avere trovato una logica errata, te la spiego. Se non è possibile mettere il camper in piano sappiamo che non indica nemmeno il numero di cunei necessari e il neon è rosso . Ma se aumento la tolleranza per definire che il camper è in piano non vedo avvicinarsi la possibilità di mostrare quanti cunei possono bastare... Anzi a volte si passa da rosso a verde senza vedere nemmeno arancione. Penso che punti sempre e comunque al centro ma se aumento la tolleranza dovrei anche poter accontentarmi di avere un camper meno in piano (magari terreno molto accidentato. Inoltre dovrebbe continuare a mostrare comunque quanti cunei sarebbero consigliati per arrivare ad una tolleranza bassa anche quando diventa ok. Magari rimane verde ma ancora consigliamo quanti cunei sarebbe meglio alzare.» Aveva ragione: il calcolo puntava **sempre al centro perfetto**, qualunque tolleranza fosse scelta. La V1.6 corregge due cose:

| | V1.5 | V1.6 |
|---|---|---|
| Rosso («Non è possibile mettere in piano») e centimetri «oltre il cuneo» | contano i centimetri per il **centro perfetto**: alzando la tolleranza non cambia niente | contano i centimetri per **entrare nella tolleranza**: con una tolleranza larga il rosso comincia più in là |
| Fascia arancione (dalla tolleranza al rosso) | si **restringe** con la tolleranza (con ±2° e Fiamma Level Up 4-7-10: 1,7°): «si passa da rosso a verde senza arancione» | resta larga: 3,8° con ±0,5°, 4,3° con ±2° |
| Dove comincia il rosso (Fiamma Level Up 4-7-10, camper 330 × 170 cm, beccheggio con rollio a un terzo) | a 3,71° con qualunque tolleranza | a 4,33° (±0,5°), 4,59° (±0,7°, di serie), 4,98° (±1°), 5,63° (±1,5°), 6,28° (±2°) |
| In verde con una tolleranza più larga di ±0,5° | niente | **cm in grigio** per stare entro ±0,5°: sulle ruote, in un elenco «Per stare ancora meglio (±0,5°)» e in una seconda riga del banner; il banner resta «In piano» e il neon resta spento |

* **Esempi** (camper 330 × 170 cm, cunei a mano con gradino 2,5 cm e massimo 10 cm, tolleranza ±0,7° di serie; calcolati con il codice): beccheggio **5°** → la V1.5 dice **rosso** (servirebbero 28,8 cm per il centro), la V1.6 **arancione** con RL e RR 24,9 cm «oltre il cuneo» (per entrare nei ±0,7° ne bastano 24,8); beccheggio 5,2° → rosso anche nella V1.6 (26,0 cm: più di 25); beccheggio 3° con rollio 3° → da rosso ad arancione (RL 7,5 cm e RR 20,3 cm). Con ±2°, gradino 3 cm e passo 345 cm (provato nel browser con gli stessi dati salvati): a 5,5° la V1.5 è rossa e la V1.6 è arancione con 21,2 cm; a 1,9° la V1.6 resta **verde** e mostra in grigio RL e RR 9,0 cm.
* **Il consiglio in grigio** compare solo se (a) la tolleranza scelta è più larga di ±0,5°, (b) il camper è verde ma **non già entro ±0,5°**, (c) i cunei scelti portano davvero entro ±0,5°. Con la tolleranza già ≤ ±0,5° non compare mai; quando i cunei non bastano non si mostra niente (meglio nessun consiglio che uno che non porta entro ±0,5°). **±0,5° è fisso**, non c'è un cursore (scelta dell'utente: prima aveva detto 0,7°, poi «Ci ho ripensato… quella da 0,5»). Per non comparire e sparire a ogni misura ha la stessa isteresi del verde (da «già entro ±0,5°» si esce solo oltre ±0,625°).
* **Limiti, detti chiaramente** (`CHANGELOG.md`, voce «1.6»): il consiglio normale (quello arancione, con i cunei che bastano) **punta ancora verso il centro** — non l'ho toccato perché non era nella richiesta — e con una tolleranza larga può proporre gradini più alti del necessario; con la rampa continua e, soprattutto, con i cunei molto distanziati (Fiamma Level Up Premium 7-13-17 a ±0,7°: circa 14% dei casi possibili) il consiglio in grigio compare di rado; in vista orizzontale a schermo fisso non c'è l'elenco (restano i cm in grigio sulle ruote e la seconda riga del banner).
* **Prove sulla V1.6** (tutte simulazioni su un computer; comandi, esiti e orari: `docs/verifiche/2026-12-06_V1.6.md`): **365 controlli** dei calcoli, **63 rotture di prova su 63**, **1.932 controlli nel browser** in 17 file (la serie completa, compresi i **78 nuovi** di `ui_test_ideal.py`), **20 su 20 rotture del popup**, **20 su 20 rotture del tema** (nel browser) e la prova dell'aggiornamento **dalla V1.5 con dati già salvati** (40 controlli: gli stessi dati danno rosso nella V1.5 e arancione nella V1.6). Alla prima passata della serie nel browser 6 controlli erano falliti (attese vecchie in 3 file di prova, non difetti dell'app) e alla seconda 1 (un caso Milenco sul confine fra due piani quasi pari, instabile anche con la V1.5): ho corretto soltanto i test e rifatto la serie da capo; alla terza sono passati tutti. La V1.6 **non è dichiarata stabile** (non l'ha chiesto l'utente).
* **Mai provato su un telefono vero:** come si legge il grigio (al sole, sul monitor in cast), se ±0,5° è una soglia comoda, e se il rosso che comincia più in là corrisponde a ciò che serve davvero su un terreno accidentato.
* Le **due schermate nuove** (`17…` scuro e `18…` chiaro: il consiglio in grigio) sono della V1.6; le altre sono precedenti.
* **Per riprendere il lavoro in una nuova chat:** aprire `RIPARTIRE_QUI.md`. La storia di tutte le versioni, con impronte e nomi vecchi e nuovi, è in `STORICO_VERSIONI.md`.

**Prima, nella V1.5 (2026-12-06): il tema.** L'interruttore del tema chiaro o scuro in Impostazioni; l'app parte sempre scura. Voce completa in `CHANGELOG.md` («1.5»), esiti delle prove in `docs/verifiche/2026-12-06_V1.5.md`.

---

## V1.5: il tema chiaro o scuro, a scelta in Impostazioni (2026-12-06)

L'utente ha chiesto: «Mettiamo il toggle tema chiaro o scuro di default parte il tena scuro. Mettiamola sempre in impostazioni». La V1.5 è la V1.4 con **un interruttore del tema**: in **Impostazioni**, in un riquadro nuovo **«Tema»** fra «Lingua» e «Visualizzazione», due scelte, **Scuro** e **Chiaro** (in inglese *Dark* e *Light*). **L'app parte sempre scura**, anche con il telefono in tema chiaro, e la scelta fatta si **salva** con le altre impostazioni.

| | V1.4 | V1.5 |
|---|---|---|
| Tema alla prima apertura | quello del telefono | **sempre scuro** |
| Dove si cambia | solo con le impostazioni del telefono | **Impostazioni → Tema → Scuro / Chiaro** |
| Il telefono cambia tema con l'app aperta | l'app lo seguiva | non cambia niente |
| Dopo aver chiuso e riaperto l'app | — | la scelta resta |
| «Ripristina impostazioni predefinite» e ripristino di una copia di sicurezza | — | **non cambiano il tema** (come la lingua) |
| Colore della barra del browser | seguiva il telefono | segue il tema scelto |
| Schermata di avvio dell'app installata | chiara | **scura** (il manifest ha un colore solo e non può seguire l'interruttore) |

* **Chi ha un telefono in tema chiaro e ha già la V1.4 vedrà l'app scura dopo l'aggiornamento**, finché non sceglie «Chiaro»: è la conseguenza voluta di «di default parte il tema scuro», ma è un cambiamento visibile.
* **Niente altro è cambiato.** I **colori sono quelli della V1.4** (i 18 colori di ciascuno dei due temi, letti dalla V1.4 e dalla V1.5 e confrontati); i calcoli, i sensori, il neon, le due domande, «Dona con PayPal» e «Dillo ad un amico!», il popup per iPhone e iPad e le icone nemmeno. **I nomi interni** (`camper-in-piano.v1`, `camper-in-piano`) **non sono cambiati**: chi aggiorna dalla V1.4 non perde piani né impostazioni (provato). Non ho aggiunto una terza scelta «Automatico», che non era richiesta; le interpretazioni da confermare sono elencate nella voce «1.5» di `CHANGELOG.md`.
* **Prove sulla V1.5** (tutte simulazioni su un computer; comandi, esiti e orari: `docs/verifiche/2026-12-06_V1.5.md`): **344 controlli** dei calcoli, **48 rotture di prova su 48**, **1.845 controlli nel browser** in 16 file (la serie completa, compresi i **206 nuovi del tema**; alla prima passata 3 controlli sono falliti perché tre test aspettavano ancora il vecchio ordine dei riquadri di Impostazioni — non era un difetto dell'app: corretti i test e rilanciati, passano), **20 rotture del popup su 20**, **20 rotture del tema su 20** (nel browser) e la prova dell'aggiornamento **dalla V1.4 con dati già salvati e il telefono in tema chiaro** (33 controlli). Dopo la V1.3.3 stabile è la prima versione con la serie lunga rifatta **tutta**: la V1.5 si può dichiarare «stabile» quando l'utente lo chiede; per ora **non lo è**.
* **Mai provato su un telefono vero:** come si vedono i due temi sul Pixel, la schermata di avvio scura dell'app installata e l'aggiornamento del manifest su un'app già installata.
* **Una trappola trovata nei test, non nell'app, e corretta:** il primo programmino di prova che forzava il tema faceva perdere, a caso, i dati preparati dalle prove (8 volte su 120, poi 18 su 100). È raccontata nel `CHANGELOG.md`; senza correggerla la serie nel browser avrebbe fallito a caso.
* Le due **schermate nuove** (`15…` scuro e `16…` chiaro: le Impostazioni con il riquadro «Tema») sono della V1.5; le altre sono precedenti.
* **Per riprendere il lavoro in una nuova chat:** aprire `RIPARTIRE_QUI.md`. La storia di tutte le versioni, con impronte e nomi vecchi e nuovi, è in `STORICO_VERSIONI.md`.

**Prima, nella V1.4 (2026-12-06): il nome.** Il prodotto e il progetto diventarono «Donkey Level» (in italiano, dentro l'app, «Ciuchino Level»): la V1.4 era la V1.3.3 stabile con **soltanto i nomi cambiati**, dimostrato byte per byte. La tabella dei nomi è in `STORICO_VERSIONI.md` (§3), la voce completa in `CHANGELOG.md` («1.4»), gli esiti delle prove in `docs/verifiche/2026-12-06_V1.4.md`.

---

## ★ La versione ufficiale V1.6

> ### `DonkeyLevel_V1.6.html`
> App completa in **un solo file** (568.956 byte) · SHA-256 `7b7c1c6b07adab18e1f2bcb380ba938d947da7be59d37a8b23604ba1c4968bd2`

* È identica, byte per byte, a `release/index.html`. È la V1.5 con la logica della tolleranza corretta (vedi sopra: 568.956 byte contro 563.694; la V1.5 era la V1.4 con il tema scelto: 563.694 contro 560.763; la V1.4 era la V1.3.3 con i nomi nuovi: 560.461 byte). Le **due novità della V1.3.3**, ancora tutte lì, sono: (1) il pulsante **«Dona con PayPal»** ha il **link nuovo** dato dall'utente (titolo della donazione in cinque lingue: «Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!»); (2) **su iPhone e iPad, all'avvio, compare l'asino con gli occhiali da sole** («Sorry, I only work with Android!»): toccandolo si sente il raglio, e l'app resta visibile sotto, scurita, ma **non si può usare**.
  Il popup riconosce iPhone, iPod e iPad dall'user agent (anche l'iPad recente, che si presenta come un Mac, dal suo schermo a tocco); **Android non lo vede mai**. Non si chiude (nessun pulsante, Esc o tocco fuori) e ricompare a ogni apertura. Per **vederlo da Android o dal computer** basta aprire l'app con **`#iphone`** in fondo all'indirizzo (un'anteprima in più, non richiesta). L'immagine dell'asino è ridotta (720 px, 115 KB; l'originale è in `src/assets/originali/`) e si decodifica solo quando il popup compare: il file dell'app passa da 402.771 a 560.461 byte.
  Il link di PayPal è quello scritto dall'utente, lettera per lettera (anche «beacoup», che in francese si scrive «beaucoup»: non l'ho corretto perché è dentro il link). Sta nell'HTML (`#donateBtn`).
  Nella V1.3.3 tutto il resto era come nella V1.3.2: il calcolo, il neon, i sensori, le due domande, le due scelte «Dona con PayPal» e «Dillo ad un amico!» e la tolleranza predefinita 0,7° non sono stati toccati. Nella V1.3.3 cambiarono solo il piè di pagina («versione 1.3.3») e il nome della cache del service worker (`camper-in-piano-v1.3.3`); nella V1.4 cambiarono soltanto i nomi; nella V1.5 cambiarono il tema, il piè di pagina («versione 1.5»), la cache (`donkey-level-v1.5`) e i due colori del manifest; nella V1.6 cambiano il calcolo della tolleranza e il consiglio in grigio (sopra), il piè di pagina («versione 1.6») e la cache (`donkey-level-v1.6`).
* **L'aggiornamento della V1.3.1 ha funzionato** (riferito dall'utente): l'app installata sul telefono si è aggiornata, ma per vederlo ha dovuto chiuderla; i tempi non sono stati misurati e non gli interessano. Per questo né la V1.3.3, né la V1.4, né la V1.5, né la V1.6 **aggiungono alcun codice di aggiornamento** (vedi «Aggiornare una versione già pubblicata»). Rispetto alla V1.5 cambiano `index.html` e `sw.js` (il nome della memoria): il manifest e le quattro icone sono identici (provato, `cmp`).
* La **V1.5** (563.694 byte, SHA-256 `5f232a1828f992886b5beb198b96a42d98a086a0ad34b6eeac814a38745a6919`), la **V1.4** (560.763 byte, SHA-256 `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967`), la **V1.3.3** (stabile), la **V1.3.2**, la **V1.3.1**, la **V1.3**, la **V1.2**, la **V1.1** e la **V1.0** sono conservate intatte in `archivio/` (V1.3.3: 560.461 byte, SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`; V1.3.2: 402.771 byte, SHA-256 `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232`; V1.3.1: 401.151 byte, SHA-256 `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6`; V1.3: 399.937 byte, SHA-256 `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964`; V1.2: 390.619 byte, SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`; V1.1: 338.119 byte, SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`; V1.0: 337.656 byte, SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`). I file hanno il **nome nuovo** (`archivio/DonkeyLevel_V1.0.html` … `_V1.5.html`; prima `CiuchinoCamperLevel_…` e, ancora prima, `CiuchinoLevel_…`): il contenuto e le impronte sono gli stessi.
* Per **installarla come app** e usarla senza rete servono anche gli altri 6 file di `release/` (service worker, manifest, 4 icone): vedi sotto. **Per aggiornare una app già pubblicata non basta sostituire l'HTML**: vedi «Aggiornare una versione già pubblicata».
* Per controllare che nulla sia stato modificato: `node tools/verify-release.mjs` (le 34 impronte). Il confronto «la V1.4 è la V1.3.3 con i soli nomi» (`tools/verify-rename.mjs`) resta nella cartella e nello ZIP della V1.4.

> **Che cosa è stato provato della V1.6 e che cosa no.** Provato (sempre con simulazioni su un computer): che il rosso cominci più in là con la tolleranza (da 4,33° con ±0,5° a 6,28° con ±2°, Fiamma Level Up 4-7-10) e che la fascia arancione non si restringa; che «oltre il cuneo» mostri i centimetri per entrare nella tolleranza (e un cuneo solo quando basta); che in verde compaiano i cm in grigio solo quando i cunei scelti portano entro ±0,5°, con isteresi, con neon spento e banner «In piano»; in italiano e in inglese, con tema scuro e chiaro, in verticale su vari schermi e in orizzontale a schermo fisso (sei misure, fino a 915 × 332 px), senza testi che escono dalle ruote; che l'aggiornamento dalla V1.5 mantenga dati e tema scelto; che i colori siano quelli della V1.5; e tutta la serie di prima, rifatta. **Non provato:** qualunque cosa su un **telefono vero** (leggibilità del grigio al sole, sensori veri con rumore e vibrazioni, terreni accidentati veri).
>
> **Che cosa è stato provato della V1.5 (il tema) e che cosa no.** Provato (sempre con simulazioni su un computer): che l'app parta scura anche con il telefono in tema chiaro; che si passi a «Chiaro» e si torni a «Scuro» con un tocco o con la tastiera; che la scelta resti dopo la chiusura; che il primo disegno sia già del tema giusto (nessun lampo scuro); che dati vecchi o rovinati diano lo scuro, senza errori; che con la memoria locale bloccata l'app parta scura e funzioni; che lingua, «Ripristina» e copia di sicurezza non cambino il tema; che il riquadro stia in tutti gli schermi stretti (320, 360 e 412 px) in tutte le combinazioni di tema e lingua, con testo leggibile; che i colori siano quelli della V1.4; l'aggiornamento dalla V1.4 con dati già salvati; e tutta la serie di prima. **Non provato:** qualunque cosa su un **telefono vero**: i due temi sul Pixel, la schermata di avvio scura dell'app installata, l'aggiornamento del manifest dove l'app è già installata (si fonda sulla documentazione di Chrome).
>
> **Stato onesto della V1.6** (eredita tutto ciò che valeva per la V1.3.3). Tutte le prove sono simulazioni su un computer (sensori finti, Bluetooth e USB finti, schermo intero e blocco della rotazione finti, menu «Condividi», appunti e pagina PayPal finti, e un Chromium che si finge iPhone o iPad). Le prime versioni sono state usate dall'utente sul suo Pixel 9 Pro XL;
> le ultime modifiche (modelli di cunei, 2 o 3 cunei, un cuneo solo, neon, icona, inglese, le due domande della V1.3, il pulsante «Condividi» della V1.3.1, le due scelte «Dona con PayPal» e «Dillo ad un amico!» della V1.3.2, il **popup dell'asino per iPhone e iPad** (V1.3.3), il **nome nuovo** (V1.4), l'**interruttore del tema** (V1.5) e ora la **tolleranza che conta**, con il consiglio in grigio (V1.6)) **non sono ancora state provate sul telefono né sul camper**, e il parser del sensore WitMotion non è mai stato provato con un sensore vero.
> **Di «Dillo ad un amico!» si è provato solo che l'app chieda il menu con il link giusto** (con un menu e degli appunti finti), non che WhatsApp o un'altra app lo riceva né come lo mostri Android; il messaggio di ripiego («Link copiato.») non si cancella se si cambia lingua subito dopo.
> **Il popup dell'asino non è mai stato visto su un iPhone o un iPad veri.** Si è provato, con un Chromium che si finge iPhone e iPad, che compaia, che l'app sotto resti ferma e che un tocco sull'asino faccia partire il raglio; **non si sa** come lo mostri Safari, se il raglio si senta con l'interruttore del silenzioso e con il volume basso, né come si comporti nell'app aggiunta alla schermata Home. Su Android e sul computer non compare (provato con un Pixel, un Mac e un Windows finti).
> **Il nuovo link di «Dona con PayPal» non è stato provato da me**: l'utente ha chiesto di non fare altri test e ha detto di averlo già provato lui. Ho solo controllato, senza rete, che nel codice sia uguale, lettera per lettera, a quello del suo messaggio; **PayPal non è mai stato contattato**. «Merci beacoup» nel titolo e «whit» (per «with») nell'immagine dell'asino sono scritti come me li ha dati l'utente: non li ho corretti.
> **Le prove lunghe sono state rifatte sulla V1.3.3 alla chiusura stabile** (2026-12-05/06; alla consegna della V1.3.3 non lo erano, su richiesta dell'utente): 333 controlli dei calcoli, 38 rotture di prova del codice (26 più 12 del popup), 1.636 controlli nel browser in 15 file, 20 rotture del popup nel browser, ricostruzione, impronte e icone rigenerate; poi tutta la serie di nuovo su un'estrazione pulita dello ZIP. Esiti in `docs/verifiche/2026-12-05_V1.3.3-stabile.md` e nel `CHANGELOG.md` (voce «1.3.3 stabile»).
> Restano **simulazioni su un computer**: né il popup né il link PayPal sono stati provati da me su un telefono (il link lo ha provato l'utente).
> **L'aggiornamento della V1.3.1 ha funzionato** (l'app installata si è aggiornata dopo averla chiusa, come riferito dall'utente; tempi non misurati): la V1.3.2, la V1.3.3, la V1.4, la V1.5 e la V1.6 non aggiungono alcun codice di aggiornamento.
> **L'app si fida della risposta «A sinistra / A destra»**: non controlla da che parte il telefono è davvero girato, e il blocco della rotazione resta generico («orizzontale»). **Le interpretazioni della richiesta** (la domanda solo con il telefono come sensore; Annulla = nessun cambio; il ritorno a «Cabina» a ogni rientro in verticale; la conferma della tolleranza dopo 0,35 s; il passaggio da 0,6° a 0,7° per chi aveva il vecchio predefinito)
> sono scritte nel `CHANGELOG.md` e si cambiano con una riga; le soglie del neon e l'inglese (non riletto da una persona di madrelingua) restano da confermare con l'uso.
> Le altezze dei due modelli aggiunti nella V1.1 sono lette da un disegno quotato, non misurate sui cunei. Con la tolleranza di prima (0,6°) il Fiamma Level Up Premium poteva non arrivare in piano su circa 1 terreno simulato su 70 (i cunei «rimbalzano» fra davanti e dietro): **con il nuovo predefinito 0,7° il problema non tocca più nessuno dei sei modelli, ma ricompare con tolleranze più strette.** L'elenco completo dei limiti è in [`PROJECT_STATE.md`](PROJECT_STATE.md), §10.

---

## Cosa c'è in questa cartella

```
DonkeyLevel-V1.6/
├── DonkeyLevel_V1.6.html     ← FILE UFFICIALE V1.6 (l'app in un solo file)
├── RIPARTIRE_QUI.md          ← da aprire per primo in una nuova chat: che cosa leggere, quali comandi lanciare, che cosa non toccare
├── README.md                 ← questo file: installare, usare, sviluppare
├── STORICO_VERSIONI.md       ← tutte le versioni (V1.0 → V1.6): date, file, impronte, novità, prove, nomi vecchi e nuovi
├── PROJECT_STATE.md          ← stato del progetto: architettura, modello matematico, decisioni, problemi noti
├── CHANGELOG.md              ← registro delle versioni (V1.6, V1.5, V1.4, V1.3.3 stabile, V1.3.3, V1.3.2, V1.3.1, V1.3, V1.2, V1.1, V1.0 e storia precedente)
├── FILES.md                  ← elenco di tutti i file e di tutte le risorse necessarie
├── SHA256SUMS.txt            ← impronte SHA-256 dei file congelati
├── package.json              ← comandi di comodo (npm run …); non ha dipendenze
├── archivio/                 ← la V1.0, la V1.1, la V1.2, la V1.3, la V1.3.1, la V1.3.2, la V1.3.3 (stabile), la V1.4 e la V1.5 ufficiali (un solo file ciascuna), intatte, per confronto
├── release/                  ← pacchetto PWA da pubblicare, 7 file — CONGELATO, non si modifica
├── src/                      ← sorgenti da cui si ricostruisce release/ (template, service worker, manifest, icone, caratteri, raglio, immagine dell'asino)
├── tools/                    ← build, verifica, studio statistico, generatori di icone e dell'immagine dell'asino
├── tests/                    ← test dei calcoli (Node) e test nel browser (Python + Playwright); più, a parte, la prova dell'aggiornamento dalla V1.5 e le rotture di prova nel browser (popup, tema)
└── docs/                     ← screenshots/ (18 schermate di simulazione su computer: le prime 14 della V1.3.3 e precedenti, la 15 e la 16 della V1.5, le ultime due della V1.6) e verifiche/ (esiti delle prove: chiusura stabile della V1.3.3, V1.4, V1.5 e V1.6)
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
![Impostazioni con il tema scuro (quello di serie)](docs/screenshots/15-tema-scuro.png)
![Impostazioni con il tema chiaro](docs/screenshots/16-tema-chiaro.png)
![Il consiglio in grigio con il tema scuro: già in piano, ma si può stare ancora meglio](docs/screenshots/17-consiglio-grigio-scuro.png)
![Il consiglio in grigio con il tema chiaro](docs/screenshots/18-consiglio-grigio-chiaro.png)

*(Schermate di simulazione su un computer: `06…` e `07…` il neon, `08…` l'app in inglese e `09…` l'icona in alto a destra del disegno, fatte con la V1.2; `10…` la domanda sul lato di rotazione e `11…` la conferma della tolleranza, fatte con la V1.3 (la tolleranza predefinita si vede: ±0,7°); `12…` il pulsante «Condividi» in fondo a Impostazioni, fatta con la V1.3.1 (com'era allora, con il vecchio testo); `13…` le due scelte aperte, «Dona con PayPal» a sinistra e «Dillo ad un amico!» a destra, fatta con la V1.3.2; `14…` il popup dell'asino su iPhone e iPad, fatta con la V1.3.3 (un Chromium che si finge iPhone: l'app si vede scurita e sfocata sotto). `15…` e `16…` le Impostazioni con il nuovo riquadro «Tema», scuro (quello di serie) e chiaro, fatte con la V1.5 (un Chromium che si finge un telefono di 412 × 915 px). `17…` e `18…` il consiglio «Per stare ancora meglio (±0,5°)» in grigio, con il camper già in verde (beccheggio 0,66°, tolleranza ±0,7° di serie), in tema scuro e chiaro, fatte con la V1.6 (lo stesso telefono finto). In `docs/screenshots/` ci sono anche `01…`–`05…`, fatte con la V1.0 e non rifatte:
le ruote da alzare, la vista orizzontale e le impostazioni dei cunei, senza neon né icona. **Le prime 14 sono precedenti alla V1.4 e mostrano ancora il nome di prima, «Camper in Piano», in alto: non sono state rifatte; le ultime quattro mostrano il nome nuovo.**)*

---

## Installare e usare

**Serve:** Chrome su Android e un indirizzo **https**. Chrome non dà i sensori di movimento alle pagine aperte da file o da indirizzi senza https. **Su iPhone e iPad l'app non si usa** (dalla V1.3.3 compare l'asino con gli occhiali da sole e basta).

1. **Pubblica** i **7 file di `release/`** (già estratti, tutti nella *stessa cartella*) su un sito https: il tuo hosting oppure GitHub Pages.
   I file sono: `index.html`, `sw.js`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `icon-maskable-192.png`, `icon-maskable-512.png`.
   Questo progetto non contiene alcuna configurazione di hosting e non ha pubblicato nulla: è una scelta di chi lo possiede. Funziona anche in una sottocartella (percorsi relativi).
2. **Apri** l'indirizzo con Chrome sul telefono → menu ⋮ → **Installa app**. Se si apre come una normale pagina internet invece che a schermo intero, apri Impostazioni › *Installa come app*: il pannello dice quale file manca o che cosa non va.
3. **Impostazioni:** lingua (italiano o inglese), **tema (scuro, che è quello di serie, o chiaro)**, passo e carreggiata del camper (cm), modello dei cunei (o gradino e altezza massima a mano), quanti cunei hai (2 o 3), tolleranza (parte da 0,7°; quando sposti il cursore l'app chiede se salvare), e come è rivolta la parte alta del telefono. In fondo, il pulsante **«Ti piace Ciuchino Level?»** (in inglese «Like Donkey Level?») apre due scelte: **«Dona con PayPal»** (a sinistra, apre la pagina di donazione) e **«Dillo ad un amico!»** (a destra, manda il link dell'app con il menu «Condividi» del telefono).
4. **Piani › Memorizza piano:** con il camper già **in piano** (controllato con una livella a bolla) e il telefono appoggiato nel posto che userai di solito. Servono 5 secondi.
5. **Livella:** l'app mostra beccheggio e rollio e dice quali ruote alzare («Solleva 2 ruote», «Basta un cuneo»…), con una luce **arancione** lenta dietro il camper. Sali sui cunei, l'app rilegge, e quando è verde sei in piano (la luce si spegne). Se la tolleranza che hai scelto è più larga di ±0,5° e sei già in verde, l'app può mostrare **in grigio** quali ruote alzare ancora, e di quanto, per scendere entro ±0,5°: è solo un consiglio, puoi fermarti.
   Se i cunei che hai scelto non bastano **nemmeno per entrare nella tolleranza che hai scelto** (più è larga, più il rosso arriva tardi), la luce è **rossa** e l'app dice «**Non è possibile mettere in piano**»: cerca un punto meno inclinato.

Facoltativi, in Impostazioni: bip e vibrazione, **raglio dopo 4 secondi di bolla verde**, vista **orizzontale a schermo fisso** (per un monitor in cast: da Impostazioni, oppure con l'**icona** in alto a destra del disegno quando il telefono è in verticale: l'app chiede prima **da che parte ruoti il telefono** e, tornando in verticale, rimette la parte alta verso la cabina), schermo sempre acceso, sensore esterno.
Senza sensori si può provare tutto con «Simulazione».

Sensore esterno (Bluetooth o USB): vedi [`PROJECT_STATE.md`](PROJECT_STATE.md) §6–7. Via USB serve un cavo OTG.

### Aggiornare una versione già pubblicata

Non basta sostituire il solo `index.html`: il telefono usa il **service worker** (`sw.js`), che cambia a ogni versione (il nome della sua cache dice `v1.6`). Carica **tutti e 7 i file di `release/`** sopra quelli vecchi, con gli stessi nomi (dalla V1.5 alla V1.6 cambiano `index.html` e `sw.js`: il manifest e le icone sono identici, ma ricaricarli non fa danni).
Apri l'app: la prima volta scarica la versione nuova, **alla seconda apertura** la vedi (il piè di pagina dice «versione 1.6»). Piani e impostazioni salvati restano sul telefono.
Questi tempi sono quelli **previsti** dal codice e dalla documentazione (GitHub Pages può impiegare una decina di minuti a pubblicare e altri 10 a smettere di servire i file vecchi; l'app va chiusa e riaperta, non solo rimessa in primo piano). **Dalla V1.5 alla V1.6** (prova `tests/ui/upgrade_from_1_5.py`, su un server locale con un service worker vero e un telefono finto): con i file nuovi sul sito, la riapertura mostra «versione 1.6», la memoria `donkey-level-v1.5` è sparita (resta solo `donkey-level-v1.6`), **piani, impostazioni e tema scelto restano** (il testo salvato nel telefono è identico a prima: l'aggiornamento non scrive niente), l'app si apre anche senza rete, e una copia di sicurezza fatta con la V1.5 si ripristina nella V1.6 senza cambiare il tema scelto. Con gli stessi dati (tolleranza ±2°, gradino 3 cm, passo 345 cm) a 5,5° di beccheggio la V1.5 mostrava il rosso e la V1.6 mostra l'arancione con i centimetri; a 1,9° resta verde e compare il consiglio in grigio. I colori dei due temi sono quelli della V1.5. **Dalla V1.4 alla V1.5** (prova `upgrade_from_1_4.py`, nella cartella della V1.5) l'app diventava scura anche con il telefono in tema chiaro, finché non si sceglieva «Chiaro»; la **schermata di avvio** e la barra di sistema dell'app installata diventano scure con il manifest della V1.5, quando Chrome aggiorna l'app installata: **non provato su un telefono**. **Con la V1.3.1 l'utente ha provato**: l'app installata sul suo telefono si è aggiornata, ma ha dovuto **chiuderla** per vedere la versione nuova; dopo quanto tempo non è stato misurato e non gli interessa («ci sta che l'aggiornamento dei sistemi sia anche ritardato di diverso tempo»).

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
| `node tests/run-all.mjs` | **365 controlli** (344 nella V1.5: +13 in `test-core.mjs`, sul bordo della tolleranza, sul ramo «oltre il cuneo» e sul consiglio «per stare ancora meglio»; +8 in `test-neon.mjs`, sul rosso che segue la tolleranza) sui calcoli: assi, piano memorizzato, angoli, ruote e cunei, arrotondamento, modelli, parser dei sensori, raglio, installazione, neon, traduzioni, impostazioni (tolleranza, tema), riconoscimento di iPhone e iPad (pochi secondi) |
| `node tests/mutation-check.mjs` | rompe di proposito **63** punti del codice in una copia (48 fino alla V1.5, **15 nuovi** sul bordo della tolleranza, sul neon e sul consiglio in grigio) e verifica che i test se ne accorgano (circa 1 minuto e mezzo) |
| `python3 tests/ui/run-ui.py` | **1.932 controlli nel browser** in 17 file (i 1.845 della V1.5, con `ui_test_neon.py` adattato (+7), + i **78 nuovi** di `ui_test_ideal.py`), con sensori finti (circa 20 minuti e mezzo per tutti); salva le schermate in `tests/ui/_out/` |
| `python3 tests/ui/mutate-ios.py` | rompe di proposito 20 punti del popup dell'asino in una copia (velo, app ferma, popup che non si chiude, raglio, misure, riconoscimento) e verifica che `ui_test_ios.py` fallisca **per il motivo giusto** (circa 7 minuti) |
| `python3 tests/ui/mutate-theme.py` | rompe di proposito 20 punti del tema in una copia (tema di serie, colori, barra del browser, salvataggio, ripristino, copia di sicurezza, lingua, script nella testa della pagina…) e verifica che `ui_test_theme.py` fallisca **per il motivo giusto** (circa 4 minuti) |
| `node tools/build.mjs` | costruisce l'app dai sorgenti di `src/` in `build/` |
| `node tools/build.mjs --check` | ricostruisce in memoria e confronta, byte per byte, con `release/` |
| `node tools/verify-release.mjs` | controlla le impronte di `SHA256SUMS.txt` (34 file) e che il file ufficiale sia uguale a `release/index.html` |
| `python3 tests/ui/upgrade_from_1_5.py CARTELLA_release_della_V1.5` | **(nuovo)** l'aggiornamento dalla V1.5 alla V1.6 su un server locale con dati già salvati (piano, impostazioni, tema «Chiaro»): i dati restano identici e, con gli stessi dati, a 5,5° il rosso della V1.5 diventa arancione nella V1.6 e a 1,9° compare il consiglio in grigio; più il confronto dei 18 colori di ogni tema (40 controlli, circa 40 secondi); la cartella `release/` della V1.5 sta nella cartella e nello ZIP della V1.5; non fa parte di `run-ui.py` |
| `node tools/study-advice.mjs` | statistiche sui consigli dei cunei su terreni casuali simulati |

**Come è fatta.** Un solo file HTML: `src/template.html` (CSS, HTML e un solo `<script>`), con quattro segnaposto (caratteri, favicon, raglio, immagine dell'asino) che la build incorpora in base64.
La logica di calcolo sta in blocchi delimitati da marcatori (`CORE`, `PARSERS`, `BRAY`, `PWA`, dalla V1.2 `I18N`, il dizionario inglese, dalla V1.3 `SETTINGS`, i valori predefiniti e il passaggio dei dati, e dalla V1.3.3 `PLATFORM`, il riconoscimento di iPhone e iPad) che i test estraggono e provano senza browser. Dettagli in [`PROJECT_STATE.md`](PROJECT_STATE.md) §2.

**Per cambiare qualcosa** (una versione consegnata non si tocca: ogni modifica fa una nuova versione; per aggiungere un modello di cunei basta una riga in `WEDGE_PRESETS`, per un testo nuovo `t('testo italiano')` più una voce in `EN`, per cambiare le soglie del neon due costanti, per cambiare il link di «Dillo ad un amico!» la costante `SHARE_URL` (e `LINK` in `ui_test_share.py`), per cambiare il link della donazione l'`href` di `#donateBtn` (e `DONATE` in `ui_test_support.py`), per cambiare l'immagine dell'asino `tools/make_donkey.py`, per cambiare la tolleranza predefinita `DEFAULTS.tol` nel blocco `SETTINGS` (e, se i dati già salvati devono seguirla, `OLD_TOL` e `DATA_VER`), per cambiare i colori dei due temi le variabili di `:root` (scuro) e di `:root[data-theme="light"]` (chiaro) e `THEME_COLOR` (barra del browser), per cambiare il tema di serie `DEFAULTS.theme` (e lo script nella testa della pagina), per cambiare la tolleranza «bassa» del consiglio in grigio `IDEAL_TOL` (e il millimetro di scarto `EDGE_IN`) nel blocco `CORE`: vedi `PROJECT_STATE.md` §3.10, §4 e §13):
1. modifica `src/template.html` (o gli altri file di `src/`), una modifica piccola per volta;
2. `node tools/build.mjs` e prova l'app da `build/` servita in https o da `localhost`;
3. lancia i test (tabella sopra) e, se hai cambiato le costanti del calcolo, `node tools/study-advice.mjs`;
4. per pubblicare: aggiorna il numero di versione nel piè di pagina, il nome della cache in `src/pwa/sw.js` (senza, i telefoni restano sulla versione vecchia), `package.json`, `CHANGELOG.md` e `SHA256SUMS.txt`. I nomi interni (`camper-in-piano.v1` e il campo `app` della copia di sicurezza) **non si rinominano** (`PROJECT_STATE.md` §0).

I test leggono `release/index.html`: per provare una versione nuova copia lì la build, oppure cambia il percorso nei test.

---

## Documenti

* [`RIPARTIRE_QUI.md`](RIPARTIRE_QUI.md) — **da aprire per primo** in una nuova chat: l'ordine di lettura, i comandi di controllo con l'esito atteso, che cosa non toccare, i patti di lavoro con l'utente, le idee aperte e un testo pronto da incollare.
* [`STORICO_VERSIONI.md`](STORICO_VERSIONI.md) — tutte le versioni dalla V1.0 alla V1.6: date, file ufficiali (nome di allora e di oggi), impronte, novità, prove, e la tabella dei nomi (Camper in Piano → Ciuchino Level → Ciuchino Camper Level → Donkey Level).
* [`PROJECT_STATE.md`](PROJECT_STATE.md) — **da leggere subito dopo** se si riprende il progetto: obiettivo, architettura, modello matematico, quattro appoggi e cunei, calibrazione, sensori, BLE/USB,
  stabilizzazione, funzioni implementate, **problemi noti**, **decisioni da non cambiare**, test.
* [`CHANGELOG.md`](CHANGELOG.md) — la voce «1.6» (la tolleranza che conta), poi «1.5» (il tema chiaro o scuro), «1.4» (il nome nuovo), «1.3.3 stabile» (chiusura e rinomina del progetto), le versioni 1.3.3, 1.3.2, 1.3.1, 1.3, 1.2, 1.1 e 1.0 e la storia che le ha precedute.
* [`FILES.md`](FILES.md) — ogni file del progetto e ogni risorsa necessaria per eseguirlo.
* [`docs/verifiche/2026-12-06_V1.6.md`](docs/verifiche/2026-12-06_V1.6.md) — gli esiti delle prove della V1.6: la serie completa, le rotture del popup e del tema, l'aggiornamento dalla V1.5, le misure del rosso e della copertura del consiglio in grigio, le trappole trovate nei test, e che cosa **non** è stato provato.
* [`docs/verifiche/2026-12-06_V1.5.md`](docs/verifiche/2026-12-06_V1.5.md) — gli esiti delle prove della V1.5: la serie completa, le rotture del tema, l'aggiornamento dalla V1.4, la trappola trovata nei test, e che cosa **non** è stato provato.
* [`docs/verifiche/2026-12-06_V1.4.md`](docs/verifiche/2026-12-06_V1.4.md) — gli esiti delle prove della V1.4: il confronto con la V1.3.3, i controlli rifatti e quelli **non** rifatti, l'aggiornamento, l'intestazione.
* [`docs/verifiche/2026-12-05_V1.3.3-stabile.md`](docs/verifiche/2026-12-05_V1.3.3-stabile.md) — gli esiti delle prove fatte per la chiusura stabile della V1.3.3: comandi, ambiente, risultati, date.

## Diritti e licenze

* **Caratteri** Barlow e Barlow Condensed: SIL Open Font License 1.1 (testi in `src/fonts/`).
* **Raglio** (`src/assets/raglio_originale.mp3`) e **immagine dell'icona** (`src/assets/originali/donkey-level-originale.png`): forniti dall'utente, che ne detiene i diritti.
* **Immagine dell'asino con gli occhiali da sole** (`src/assets/originali/ciuchino-sceglie-android-originale.png` e la copia ridotta `src/assets/ciuchino-android.webp`): fornita dall'utente (file «Ciuchino_sceglie_Android.png»), come le altre immagini del progetto.
* **Codice dell'app e dei test:** nessuna licenza è stata scelta (`package.json`: `UNLICENSED`); decide l'autore del progetto.

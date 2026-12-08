# Donkey Level — Riepilogo di passaggio (V1.7.1)

> Scritto il **2026-12-08** per chi continua il progetto altrove (una chat nuova, un altro assistente, una persona). Stato: **V1.7.1**, la V1.7 con un pulsante INFO accanto a «Token Mapbox» (voce «1.7.1» di `CHANGELOG.md`).
> **Attenzione:** `README.md`, `RIPARTIRE_QUI.md`, `PROJECT_STATE.md`, `FILES.md`, `STORICO_VERSIONI.md` e `docs/` sono ancora quelli della **V1.7** (per la V1.7.1 l'utente ha chiesto «senza documentazione e senza test»). Dove dicono «V1.7», «35 file» o «cache `donkey-level-v1.7`», per la V1.7.1 leggi «V1.7.1», «36 file», `donkey-level-v1.7.1`. Il solo documento aggiornato è `CHANGELOG.md`.

## 0. Come ripartire in cinque minuti

1. Estrai lo ZIP in una **cartella nuova e vuota**.
2. Serve **Node.js 18 o più recente** (nessun pacchetto da installare). Per le prove nel browser servono anche Python 3, `pip install playwright` e Chrome o Chromium (`CHROME_PATH=/usr/bin/google-chrome` per sceglierlo). Senza queste, build e prove dei calcoli funzionano comunque.
3. Dalla cartella principale lancia, **senza `cd` dentro sottocartelle**:

| Comando | Deve dire |
|---|---|
| `node tools/verify-release.mjs` | «Tutti i 36 file congelati coincidono con la versione 1.7.1.» |
| `node tools/build.mjs --check` | «La build dai sorgenti è identica, byte per byte, alla release.» (7 righe «OK», uscita 0) |
| `node tests/run-all.mjs` | «Tutti i 491 controlli superati.» |

4. Prima di cambiare qualsiasi cosa leggi il §2: **la V1.7.1 è consegnata e non si modifica**. Ogni cambiamento dell'app è una **versione nuova in una cartella nuova**, copiata da questa (§2.3).
5. Poi, in ordine: `RIPARTIRE_QUI.md`, `PROJECT_STATE.md` (§0, §10, §11, §13), `docs/TERRENO_MAPBOX.md`.

## 1. Decisioni prese

### 1.1 Dell'utente (contano più di ogni mia interpretazione)

**Prodotto e uso**
- Un'app per mettere il **camper in piano con i cunei**: dice su quali ruote salire e di quanto. Gira sul **Pixel 9 Pro XL**, installata come PWA; la pubblica **lui** (GitHub Pages). Sensori IMU esterni predisposti (WitMotion WT9011DCL, mai provato).
- **Funziona anche senza rete** (campeggio, montagna): un solo file HTML, nessuna libreria. L'unica rete ammessa è la richiesta a Mapbox, **solo se accende** la tolleranza automatica.
- Italiano di partenza, inglese a scelta (il testo italiano è la chiave dell'inglese). **Solo Android:** su iPhone e iPad compare l'asino con gli occhiali da sole («Sorry, I only work with Android!») e l'app resta ferma sotto.
- **Tema:** parte sempre scuro, chiaro a scelta in Impostazioni; non segue il telefono (V1.5).
- **Nome:** «Donkey Level» (prodotto, progetto, icona dell'app installata, titolo della pagina); dentro l'app in italiano «Ciuchino Level». I nomi interni dei dati **non si cambiano**.

**Calcolo e consigli**
- Cunei **2 o 3** (il 4 è stato tolto), modelli già impostati (Fiamma Level Up, Jumbo e Premium, Thule, Milenco) o gradino e altezza a mano. **Arrotondamento sempre per eccesso.** Un cuneo solo quando basta. Piano di riferimento memorizzato con il camper già in piano.
- **Neon:** rosso = «Non è possibile mettere in piano» (cunei + 15 cm), **senza nessun consiglio**; arancione = migliorabile con i cunei; spento in piano. **Raglio** dopo 4 secondi di verde.
- **Tolleranza:** di serie ±0,7°, si salva solo dopo conferma. Dalla V1.6 conta il **bordo**: rosso e centimetri «oltre il cuneo» sono quelli per *entrare* nella tolleranza. In verde, il consiglio «per stare ancora meglio» è **in grigio** e fisso a **±0,5°** (prima aveva detto 0,7°, poi «ci ho ripensato… quella da 0,5»).
- **Orizzontale a schermo fisso** per il monitor in cast; domanda «da che parte ruoti il telefono?»; tornando in verticale la parte alta è sempre «Cabina».

**Tolleranza automatica dal terreno (V1.7) e INFO (V1.7.1)**
- Mapbox **Tilequery v8**; **spenta di serie**; interruttore in Impostazioni; icona sulla pagina del camper (un tocco spegne e riaccende); da **±0,5° sull'asfalto** a **±1,5° molto disconnesso** fino al **massimo** sulla roccia (±2°); **mai due richieste a meno di 15 secondi**; senza rete l'icona «nessuna rete»; risposta inattesa → «?» e vale la tolleranza delle impostazioni. Sul resto: «studia tu».
- **V1.7.1:** soltanto un pulsante **INFO** a destra di «Token Mapbox» e un popup con le istruzioni **nel testo scritto da lui**, «senza documentazione e senza test (magari solo quello di visualizzazione del popup)».

**Metodo**
- Le **versioni consegnate non si modificano**. La **V1.3.3** è l'ultima **dichiarata stabile** (chiusa il 2026-12-05/06) ed è il punto di ritorno; dalla V1.4 in poi nessuna è stata dichiarata stabile, perché non l'ha chiesto.
- **Nessun repository creato, niente pubblicato né ospitato**: i file si consegnano come ZIP o allegati.
- **Anticopia e Google Play:** studio fatto (2026-12-06); ha deciso di **non fare niente ora** («al momento è tutto gratis»), se ne riparla in futuro; l'app deve restare usabile offline.
- Se chiede di saltare test o documentazione (V1.3.3, V1.4, V1.7.1), si rispetta, **si scrive** che cosa non è stato fatto e lo si recupera alla prima occasione.

### 1.2 Prese dall'assistente, da confermare (si cambiano con poco)
- Le tre tolleranze di mezzo, **Ghiaia 0,8° · Terra o erba 1,0° · Sabbia 1,2°**, e l'**assegnazione delle classi di Mapbox ai sei terreni** (`TERRAIN_TOL`, `TERRAIN_TRACK`, `TERRAIN_LANDUSE`).
- Da fermo nello stesso punto (entro 10 m) si **riusa la risposta**: i 15 secondi sono un minimo, non una cadenza (`TERRAIN_MOVE_M`).
- La **domanda del consenso** alla prima accensione («Attiva» / «Annulla») e **il token è dell'utente, mai nel codice**.
- Un tocco sull'icona la lascia sulla pagina (tratteggiata, «Auto spento»); per toglierla si usa l'interruttore.
- **L'inglese di tutta l'app, popup INFO compreso, l'ho scritto io**; nessun madrelingua l'ha riletto.
- Come si applicano i 15 cm del neon, l'isteresi di 2 cm e i ritardi della luce (`PROJECT_STATE.md` §10, n. 19), e le tarature del movimento (isteresi del verde 1,25 × tolleranza, soglia di movimento, finestre di misura: §11, n. 8): scelte mie, provate con simulazioni.
- **V1.7.1:** INFO si vede solo con il riquadro del token aperto (cioè con l'interruttore acceso); il popup è la finestra di sempre (`openDialog`) con una nuova opzione `rich`; l'indirizzo va a capo solo dopo una barra (`<wbr>`); la «Nota sulla carta di credito» è **tenuta com'è**, anche se sembra inesatta (§3.1).

## 2. Regole da rispettare

### 2.1 Con l'utente
- **Italiano**, messaggi **brevi e chiari**, leggibili da telefono; si comincia da ciò che è stato fatto.
- **Onestà su ciò che è solo simulato** o non provato su un telefono vero: va scritto nei messaggi e nei documenti.
- **Non creare repository, non pubblicare, non ospitare nulla senza il suo permesso.** Consegna come file.
- **Modifiche piccole, una per volta, giustificate e provate**; non toccare altro («non toccare null'altro nel codice»); non riscrivere codice che funziona.
- Dove la richiesta lascia scelte aperte («studia tu») si decide e si scrive la scelta come «da confermare» nel `CHANGELOG.md`. Per ciò che cambia una **promessa** (un token nel codice, il servizio acceso di serie, costi, licenza) **si chiede prima**.
- **Il testo che detta lui** (per esempio il popup INFO) si riporta parola per parola; se sembra inesatto si **segnala**, non lo si corregge da soli.
- **Il suo token Mapbox** (pubblico, `pk.…`) non è nel codice né in questo pacchetto: **non scriverlo in nessun file, documento o memoria**. I test usano token e risposte finti.

### 2.2 Nel codice e nei test (le trappole vere; il dettaglio è in `PROJECT_STATE.md` §11 e §13)
1. **Versione chiusa = intoccabile:** file ufficiale, `release/`, `src/template.html`, `src/pwa/`, `src/assets/`, `src/fonts/` e `archivio/` sono fermati dalle **36 impronte** di `SHA256SUMS.txt`. Anche una parola cambiata è una versione nuova.
2. **Il nome ha tre posti e due lingue** (IT «Ciuchino Level», EN «Donkey Level»; manifest e `<title>` sempre «Donkey Level»). **Non rinominare** `camper-in-piano.v1` (chiave dei dati nel telefono) né `camper-in-piano` (campo `app` della copia di sicurezza): si perderebbero i dati.
3. **Ogni testo dell'interfaccia:** italiano dentro `t('…')` **più** la voce in `EN`; apostrofi e virgolette tipografici (’ “ ”); stessi `{segnaposto}`; nessuna parola italiana nell'inglese. `node tests/test-i18n.mjs` e `ui_test_lang.py` controllano.
4. **Il nome della cache in `src/pwa/sw.js` cambia a ogni versione**, altrimenti i telefoni restano sulla vecchia. Per ogni versione anche: piè di pagina (HTML **e** la sua voce `EN`), `package.json`, `CHANGELOG.md`, `SHA256SUMS.txt`, il nome del file ufficiale in `tests/ui/_paths.py` e `tools/verify-release.mjs`, e i test che citano versione o cache (per la V1.7.1: `pwa_test.py`, `ui_test_support.py`; elenco completo in `RIPARTIRE_QUI.md` §6).
5. **La logica sta nei blocchi puri** (`CORE`, `PARSERS`, `I18N`, `PLATFORM`, `SETTINGS`, `TERRAIN`, `BRAY`, `PWA`, fra `// ==== NOME START ====` e `END`) e **non tocca la pagina**: i test Node ne estraggono il testo da `release/index.html`. **`test-terrain.mjs` esamina il tratto dal commento «Terreno: il servizio (V1.7)» a `// ==== BRAY START ====` e vieta la scritta «console.»**: codice o testi con «console.mapbox.com» vanno **fuori** da quel tratto (il popup INFO sta dopo `openDialog`).
6. **Ogni domanda passa da `openDialog`**, con un'uscita sicura (`cancel`). Dalla V1.7.1 accetta `rich` (una funzione che riempie `#dlgRich`) per corpi con elenco e collegamento; senza `rich` le altre domande sono quelle di prima (lo controlla lo scenario `info`). Non scrivere una seconda finestra.
7. **Il calcolo non conosce il terreno:** riceve la tolleranza già scelta da `terrCfg()`. Rosso e centimetri «oltre» usano `edge` (bordo), **non `raw`** (centro); `EDGE_IN` (1 mm) non si toglie; il consiglio in grigio è fisso a `IDEAL_TOL` = 0,5°.
8. **Mapbox:** spento di serie; **nessun token nel codice** (solo `pk.`, mai `sk.`/`tk.`); **niente senza il consenso**; **almeno 15 secondi fra due richieste, sempre** (anche con accendi/spegni ripetuti, «Prova il token», errori: `TERRAIN_GAP_MS`); token, coordinate e risposte non si salvano, non entrano nella copia di sicurezza né nella memoria dell'app; richiesta senza cookie e senza cache.
9. **Tema:** `dark` o `light`, parte scuro; `themeOf` e lo script nella testa della pagina devono dare lo stesso risultato. Nei test del browser per l'app chiara si usa `theme_script('light')` (`tests/ui/_paths.py`), **mai** `color_scheme` né scritture nel salvataggio all'avvio.
10. **Test nel browser:** il raglio misura 4 secondi (ammessi 3,95–4,5): a computer occupato può fallire senza difetti, rilancia solo `ui_test_bray.py` a computer libero. Per simulare il dito usa `Input.dispatchTouchEvent` (touchStart, touchMove, touchEnd) su un controllo che scorre di sicuro: `Input.synthesizeScrollGesture` in questo ambiente non muove nemmeno la pagina. In orizzontale a schermo basso tieni il dito dentro la finestra.
11. **Prove di rottura** (`mutation-check.mjs`, `mutate-ios.py`, `mutate-theme.py`): se una rottura **non** viene rilevata, la lacuna è del test, si rafforza il test, non si toglie la rottura.

### 2.3 Come si fa una versione nuova (in breve; il dettaglio è in `RIPARTIRE_QUI.md` §6)
1. Chiedi che cosa vuole; **una modifica piccola per volta**.
2. **Copia l'intera cartella** in una nuova (per esempio `DonkeyLevel-V1.7.2/`) e lavora **solo lì**. Nella nuova, `DonkeyLevel_V1.7.1.html` va in `archivio/` **senza cambiarlo**; il file ufficiale nuovo sta nella radice.
3. Modifica solo `src/`; poi `node tools/build.mjs` (scrive in `build/`) e copia i 7 file in `release/`.
4. Aggiorna numeri di versione, cache, `package.json`, `CHANGELOG.md` (voce nuova in alto), `SHA256SUMS.txt` e i documenti che cambiano (§2.2, punto 4).
5. Lancia **tutti** i controlli (`RIPARTIRE_QUI.md` §5) e scrivi nei documenti che cosa **non** hai provato.
6. Confeziona lo ZIP senza `build/`, `tests/ui/_out/`, `__pycache__/`, `*.pyc` e **consegnalo come file**.

## 3. Problemi aperti

### 3.1 Aspettano una decisione dell'utente
1. **La «Nota sulla carta di credito» del popup (V1.7.1) è probabilmente inesatta.** Il testo è il suo, parola per parola (IT e EN): «per il piano gratuito standard (Pay-as-you-go con soglia gratuita mensile fino a 100.000 richieste Tilequery), di norma basta confermare l'indirizzo email senza dover inserire metodi di pagamento». Dalle pagine di Mapbox lette il 2026-12-07: **senza carta** l'iscrizione dà un **accesso di prova** con limiti molto più bassi (Tilequery: **10.000 richieste al mese**, **un solo token** che non si può creare né ruotare; raggiunto il limite si perde l'accesso a tutte le API finché non si aggiunge un metodo di pagamento); **con un metodo di pagamento** l'account è Pay-as-you-go e la soglia gratuita Tilequery è **100.000 al mese** (poi 1,50 $ ogni 1.000). Con al massimo 4 richieste al minuto, 10.000 richieste bastano per più di 41 ore di uso continuo: per un uso personale può bastare, ma la frase non è quella che dice Mapbox (e i limiti «possono cambiare»). Anche il «Default public token» del passo 4 potrebbe chiamarsi diversamente con l'accesso di prova (la documentazione parla di «trial token»; non l'ho visto nella schermata vera). **Non l'ho cambiata.** Proposta, **non applicata**: «senza carta di credito Mapbox dà un accesso di prova con limiti più bassi; per il piano standard Pay-as-you-go, con fino a 100.000 richieste Tilequery gratuite al mese, serve un metodo di pagamento.» Scelte: lasciarla, sostituirla o togliere la nota. Cambiarla = **versione nuova** (una voce italiana e una inglese in `src/template.html`, il testo atteso in `INFO_TXT` di `tests/ui/ui_test_terrain.py` per le due lingue, i numeri di versione).
2. **Dichiarare stabile una versione?** Dopo la V1.3.3 nessuna lo è. La V1.7 ha la serie di prove completa; la V1.7.1 **no** (§3.3).
3. **Licenza di Mapbox** (decisione sua): le clausole sull'uso «a bordo di veicoli» sono ambigue per un camper fermo; i termini del 20 ottobre 2026 non si sono potuti leggere. I costi sono fatturati da Mapbox (al massimo 4 richieste al minuto). Dal 2026-12-07 so che la soglia gratuita Tilequery è **100.000 al mese** (la V1.7 diceva «non verificato»).
4. Il **piè di pagina «i dati restano su questo telefono»** non è del tutto vero con l'automatico acceso (token e coordinate vanno a Mapbox): è un testo suo, non cambiato.
5. Il titolo del **link PayPal** contiene «beacoup» (dentro il link dato da lui): serve un link nuovo.
6. Il **nome del repository** (`App_Livella_Pva_V2`, dentro `SHARE_URL`) non dice «Donkey Level»: se lo rinomina cambia l'indirizzo e l'app va reinstallata.

### 3.2 Mai provato su un telefono vero né con il servizio vero
- **Mapbox non è mai stato chiamato davvero**: le prove usano risposte finte scritte secondo lo schema documentato. Non si sa che cosa risponda in un parcheggio o su una pista, quanto consumi la batteria con il GPS in alta precisione, come si legga l'icona al sole.
- **Nessuna versione è stata provata su un telefono vero**: tutto è Chrome del computer che finge sensori, schermi, GPS e orologio.
- **Popup INFO:** il collegamento non è mai stato aperto (si controllano indirizzo, scheda nuova, `rel`); `https://account.mapbox.com/auth/signup/` compare nei risultati di ricerca come pagina di registrazione di Mapbox, e `console.mapbox.com` con la pagina dei token è nella loro guida, ma l'icona «Copy» non c'è nella guida e non l'ho vista. Lo scorrimento con un dito è provato con eventi di tocco simulati.
- Mai visti: il popup dell'asino su iPhone e iPad veri; il WitMotion; la USB su Android; i temi e il nome «Donkey Level» sul Pixel; la prova sul campo con i cunei (`PROJECT_STATE.md` §10.1); il link PayPal (l'ha provato lui).
- L'inglese non l'ha riletto nessun madrelingua.

### 3.3 Documenti e prove rimasti indietro (consapevolmente)
- **Documenti ancora della V1.7:** `README.md`, `RIPARTIRE_QUI.md`, `PROJECT_STATE.md`, `FILES.md`, `STORICO_VERSIONI.md`, `docs/TERRENO_MAPBOX.md` e `docs/verifiche/`. Mancano la V1.7.1 nelle tabelle, una voce n. 42 in `PROJECT_STATE.md` §10, un verbale `docs/verifiche/2026-12-07_V1.7.1.md`, e l'aggiornamento di `docs/TERRENO_MAPBOX.md` §7 (il piano gratuito è ora verificato).
- **Prove della V1.7.1:** i 491 controlli dei calcoli e le prove mirate nel browser (§7). **Non rifatte:** la serie completa nel browser (18 file; V1.7: 2.285 controlli), le 167 rotture, le 20 del popup dell'asino e le 20 del tema, la prova di aggiornamento.
- `tests/ui/upgrade_from_1_6.py` è **obsoleto** (cita `donkey-level-v1.7`): serve un `upgrade_from_1_7.py`. La `release/` della V1.7 per scriverlo non è nel pacchetto ma si ricostruisce: `index.html` = `archivio/DonkeyLevel_V1.7.html`; `sw.js` = quello di `release/` con `donkey-level-v1.7` al posto di `donkey-level-v1.7.1`; manifest e icone sono identici (controllato byte per byte).
- `ui_test_install.py` e `ui_test_v7.py` controllano solo che il piè di pagina contenga «versione 1.7»: vale anche per 1.7.1, quindi **non distinguono** le due versioni.

### 3.4 Limiti noti dell'app (documentati, non da riaprire senza richiesta; elenco in `PROJECT_STATE.md` §10)
- Il layer delle strade di Mapbox **non dice se una strada è asfaltata**: ogni strada carrabile vale «asfalto» (la tolleranza più severa). Si sbaglia nel verso severo, non in quello incauto. È una stima dalla mappa (OpenStreetMap), non una misura.
- Il consiglio normale **punta ancora al centro**: con una tolleranza larga può proporre gradini più alti del necessario (`CHANGELOG.md` «1.6», «Limiti»).
- Il consiglio in grigio compare di rado con la rampa continua e con i cunei molto distanziati (Premium 7-13-17).
- Il modello fisico è un'ipotesi (molle uguali, baricentro al centro); la precisione dipende dal piano memorizzato; le altezze dei cunei sono quelle dichiarate, non misurate.

## 4. Cosa resta da fare

| # | Che cosa | Chi decide / fa |
|---|---|---|
| 1 | **Decidere la «Nota sulla carta di credito»** (§3.1, n. 1): lasciarla, sostituirla con la proposta o toglierla. Se cambia, nasce la V1.7.2 | l'utente decide; l'assistente fa |
| 2 | **Portare i documenti alla V1.7.1** (o alla versione dopo): §3.3. Il `CHANGELOG.md` è già a posto | assistente |
| 3 | **Rifare la serie completa** (browser 18 file ≈ 58 minuti, rotture ≈ 6 minuti, popup dell'asino ≈ 7, tema ≈ 4) e scrivere `upgrade_from_1_7.py` | assistente |
| 4 | **Provare sul Pixel con un token vero** (il suo, pubblico, limitato all'indirizzo dell'app): l'elenco è in `PROJECT_STATE.md` §10.1, n. 15; in più aprire il collegamento di INFO e seguire i quattro passi | l'utente |
| 5 | **Dichiarare stabile** la V1.7.x, solo se lo chiede: si fa come per la V1.3.3 (documenti, ZIP con quel nome) | l'utente chiede |
| 6 | **Idee non fatte:** scelta del terreno a mano (quando Mapbox sbaglia); un secondo servizio per sapere se la strada è sterrata; uso dell'ultima risposta anche senza rete; consiglio normale che punta al bordo; tema «Automatico»; correzione del link PayPal; rinomina del repository; protezioni anticopia e Google Play (**rimandati da lui**) | l'utente, su richiesta |

## 5. Stato e impronte

| Versione | Stato | File ufficiale | Byte | SHA-256 |
|---|---|---|---:|---|
| **V1.7.1** | **attuale**, non dichiarata stabile | `DonkeyLevel_V1.7.1.html` (= `release/index.html`) | 616.998 | `3d3784367249483584b7209d21d8bb16fd1493f115583d573c95d112bc11a797` |
| V1.7 | non dichiarata stabile; serie completa | `archivio/DonkeyLevel_V1.7.html` | 610.234 | `1afc9833ffd45c9b3daf5be341c0015d7c1da7921343b722dbee5b6d8445d481` |
| V1.6 | non dichiarata stabile; serie completa | `archivio/DonkeyLevel_V1.6.html` | 568.956 | `7b7c1c6b07adab18e1f2bcb380ba938d947da7be59d37a8b23604ba1c4968bd2` |
| **V1.3.3** | **ultima stabile** | `archivio/DonkeyLevel_V1.3.3.html` | 560.461 | `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e` |

`src/template.html` della V1.7.1: 270.000 byte, 3.867 righe, SHA-256 `e9b60cbd848339a51a3137b1ae9daaf93ab4e08083a69d0553453ad32589e136`. Dizionario inglese `EN`: 460 voci. Tutte le impronte: `STORICO_VERSIONI.md` §2 e `SHA256SUMS.txt`.

**ZIP consegnati e da conservare** (non sono in questo pacchetto): `Donkey-Level-V1.7.1.zip` (16.997.775 byte, SHA-256 `737c859482aeffe145f1cb7893ca7556bb91a59609e59bae42d8584e5b02d8e6`), `Donkey-Level-V1.7.zip` (16.630.948 byte, `4eb119a6d2104cedb8378eb7d16320a6002add0a8cca98c5dd52cb65ea15d3af`), `Donkey-Level-V1.6.zip` (15.089.361 byte, `f04b66b8790f41d44c6a49793165a857629171123ceed9c964061c8b9fd6449e`) e il progetto stabile `Ciuchino-Camper-Level-V1.3.3-STABILE.zip` (`b807e4f8d48739baccf93113eeb85539edc88c961801e2ef5fc95b5ec9bd15b4`), il punto di ritorno.

## 6. Dentro il pacchetto

| Voce | Che cos'è |
|---|---|
| `RIEPILOGO_PASSAGGIO_V1.7.1.md` | questo file |
| `CHANGELOG.md` | **aggiornato fino alla V1.7.1** (voce nuova in alto) |
| `src/` | il sorgente completo: `template.html` (HTML, CSS e JavaScript), `pwa/` (service worker, manifest), `assets/` (icone, raglio, asino), `fonts/` |
| `tools/` | `build.mjs` (costruisce i 7 file di `release/`), `verify-release.mjs` (impronte), `study-advice.mjs`, `make_icons.py`, `make_donkey.py` |
| `tests/` | 9 file di prove dei calcoli + `run-all.mjs` + `mutation-check.mjs`; `ui/` con le prove nel browser (Python + Playwright) |
| `docs/` | `TERRENO_MAPBOX.md` (la ricerca su Mapbox), `screenshots/` (25 schermate), `verifiche/` (esiti delle prove per versione) |
| **in più, perché prove e strumenti ne hanno bisogno o il riepilogo li cita** | `release/` (i 7 file da pubblicare; i test li leggono), `DonkeyLevel_V1.7.1.html` (file ufficiale), `archivio/` (i file ufficiali V1.0–V1.7: punti di ritorno), `SHA256SUMS.txt`, `package.json`, `.gitignore`, `README.md`, `RIPARTIRE_QUI.md`, `PROJECT_STATE.md`, `FILES.md`, `STORICO_VERSIONI.md` (ancora della V1.7) |
| **non inclusi** | `build/` e `tests/ui/_out/` (si generano), gli ZIP delle versioni precedenti (§5) |

## 7. Che cosa è stato controllato per questo pacchetto

Tutte **simulazioni su un computer** (Google Chrome for Testing 153.0.8010.12, Playwright 1.63.0, Node v22.23.5, Python 3.13.18), il 2026-12-08, sulla cartella di questo pacchetto o su una sua copia:
- **Copia fedele:** i 119 file della V1.7.1 copiati senza differenze (`diff -r`: 0). In più solo questo riepilogo, e `CHANGELOG.md` con la voce «1.7.1».
- **Impronte, ricostruzione e calcoli:** `verify-release` (36 file coincidono), `build --check` (identica alla release), `run-all` (491 controlli): superati.
- **Browser (copia del pacchetto):** `ui_test_terrain.py` scenari `info` 236, `settings_layout` 12 e `lang` 28; `ui_test_support.py` 146; `pwa_test.py` 20; `ui_test_v13.py` 112; `ui_test_install.py` 119; `ui_test_share.py` 100; `ui_test_lang.py` 187: tutti superati.
- **Segreti e dati personali:** nessun token Mapbox vero (solo quelli finti dei test), nessuna chiave, nessuna e-mail, nessun telefono. Restano due riferimenti che erano già nella V1.7.1: l'indirizzo GitHub dell'utente nel link di condivisione e il suo nome nei commenti di alcuni test.
- **Versioni consegnate:** la V1.3.3 stabile, la V1.5, la V1.6, la V1.7 e la V1.7.1 (cartelle e ZIP) controllate: impronte intatte, nessun file modificato.
- **Non fatto:** la serie completa nel browser, le rotture del codice, la prova di aggiornamento (§3.3); nessuna prova su un telefono vero né con Mapbox vero; il collegamento del popup non è mai stato aperto.

## 8. Testo da incollare nella chat nuova

> Riprendo il progetto «Donkey Level» (l'app web che in italiano si legge «Ciuchino Level», una livella per camper per il mio Pixel 9 Pro XL). Ti allego lo ZIP `Donkey-Level-Passaggio-V1.7.1.zip`. Prima di fare qualsiasi cosa estrailo in una cartella nuova, leggi `RIEPILOGO_PASSAGGIO_V1.7.1.md` (decisioni, regole, problemi aperti, cosa resta da fare), poi `RIPARTIRE_QUI.md` e `PROJECT_STATE.md` (§0, §10, §11, §13: sono ancora della V1.7; la V1.7.1 aggiunge solo il pulsante INFO accanto a «Token Mapbox», vedi `CHANGELOG.md`) e lancia `node tools/verify-release.mjs`, `node tools/build.mjs --check` e `node tests/run-all.mjs`. La V1.7.1 non è dichiarata stabile (l'ultima stabile è la V1.3.3, in `archivio/`) e non si modifica: ogni cambiamento è una versione nuova in una cartella nuova, copiata da questa. Rispondi in italiano, breve, leggibile da telefono; dimmi chiaramente che cosa è solo simulato e non provato su un telefono vero; non creare repository né pubblicare nulla senza il mio permesso; non scrivere il mio token Mapbox in nessun file. Per ora non cambiare niente: dimmi che cosa hai capito, che cosa hai controllato e che cosa mi chiedi.
> *(poi scrivi qui che cosa vuoi fare, per esempio: «Correggi la nota sulla carta di credito del popup INFO»)*

Fonti usate per il §3.1 (lette il 2026-12-07): [Sign up with Mapbox](https://docs.mapbox.com/accounts/guides/signup/) · [Demo access](https://docs.mapbox.com/accounts/guides/demo-access/) · [Mapbox pricing](https://www.mapbox.com/pricing)

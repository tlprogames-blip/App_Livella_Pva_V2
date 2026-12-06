# Donkey Level — Stato del progetto (versione 1.4)

> **Documento di passaggio.** Descrive il progetto com'è nella **V1.4** (2026-12-06): la V1.3.3 (2026-12-05) con **soltanto i nomi cambiati**, perché il prodotto si chiama ora **Donkey Level** (§0, §10, n. 38). La V1.3.3 è la V1.3, cioè la V1.2 (la V1.1 con il **neon** rosso/arancione e la regola «non è possibile mettere in piano», l'**icona per lo schermo intero in orizzontale** e la **scelta della lingua**)
> più la **domanda «da che parte ruoti il telefono?»** prima della vista orizzontale (con il ritorno sempre verso la cabina) e la **conferma prima di salvare la tolleranza**, che parte da **0,7°** (era 0,6°),
> più il **pulsante in fondo a Impostazioni**, sopra la riga della versione: nella V1.3.1 era «Ti piace Ciuchino? Dillo ad un amico!» e mandava il link dell'app con il menu «Condividi» del telefono (**era una prova** per vedere se un'app già installata si aggiorna da sola: **l'utente ha riferito che si è aggiornata**, dopo averla chiusa, §10, n. 26); **nella V1.3.2 si chiama «Ti piace Ciuchino Level?» e apre due scelte affiancate: a sinistra «Dona con PayPal» (un collegamento alla pagina di donazione PayPal dell'utente) e a destra «Dillo ad un amico!» (la stessa condivisione di prima)** (§10, n. 29–31),
> più, **nella V1.3.3**, il **nuovo link di «Dona con PayPal»** e il **popup dell'asino**: su **iPhone e iPad**, all'avvio, compare l'asino con gli occhiali da sole («Sorry, I only work with Android!»); toccandolo si sente il raglio; l'app resta visibile sotto, scurita, ma **ferma: non si può usare** (§10, n. 32–35). Nient'altro è stato toccato.
> Quanto è scritto qui della V1.0, della V1.1, della V1.2, della V1.3, della V1.3.1, della V1.3.2 e della V1.3.3 vale anche per la V1.4, salvo dove è indicato: per la V1.1 §0, §3.8, §4, §10 n. 10, 11, 16 e 17, §11 n. 17; per la V1.2 §0, §1, §2, §3.9, §8, §9, §10 n. 1, 11, 13 e 18–21,
> §11 n. 15 e 18–23, §12, §13, §14; per la V1.3 §0, §1, §2, §3.8, §9, §10 n. 1, 11, 16 e 22–25, §10.1 n. 8, §11 n. 10 e 24–27, §12, §13, §14; per la V1.3.1 §0, §2, §9, §10 n. 1, 11, 20 e 26–28, §10.1 n. 9, §11 n. 28, §12, §13; per la V1.3.2 §0, §1, §2, §9, §10 n. 1, 11, 20, 26, 27 e 29–31, §10.1 n. 9 e 10, §11 n. 29, §12, §13; per la V1.3.3 §0, §1, §2, §9, §10 n. 1, 4, 11, 20, 29, 30 e 32–35, §10.1 n. 11, §11 n. 30, §12, §13, §14; per la V1.4 §0, §2, §9, §10 n. 20, 28 e 36–38, §10.1 n. 12, §11 n. 31 e 32, §12, §13 n. 1, 5, 9, 13 e 16, §14. Lo scopo è che chiunque (una persona o un'altra intelligenza artificiale) possa capire il progetto e continuarlo **senza la chat in cui è nato**.
> Dove qualcosa non funziona o non è stato verificato, lo dice senza averlo corretto: la V1.0, la V1.1, la V1.2, la V1.3, la V1.3.1, la V1.3.2, la V1.3.3 e la V1.4 *documentano*, non riparano (vedi §10).
> Il codice è in `src/template.html`; i nomi di funzioni e costanti citati qui sono quelli veri e si trovano con una ricerca.
>
> **V1.4: il nome «Donkey Level» (2026-12-06).** L'utente ha chiesto di rinominare «il prodotto, l'app e tutti i riferimenti anche dentro le schermate in Donkey Level»: in italiano, dentro l'app, si legge **«Ciuchino Level»**; in inglese «Donkey Level»; dove il nome non si può tradurre (nome dell'app installata, titolo della pagina) «Donkey Level». La V1.4 è la V1.3.3 con **soltanto i nomi cambiati**: lo prova `node tools/verify-rename.mjs` (12 sostituzioni dichiarate, risultato identico byte per byte; icone identiche). I nomi interni (chiave del salvataggio, campo `app` della copia di sicurezza) **non** sono stati cambiati. **La V1.4 non è dichiarata stabile**: le prove complete non sono state rifatte (§10, n. 38; §12). L'**ultima versione stabile è la V1.3.3** (`archivio/DonkeyLevel_V1.3.3.html`).
>
> **Chiusura stabile (2026-12-05, sera).** Su richiesta dell'utente la V1.3.3 è stata chiusa come versione **stabile** e il progetto è stato rinominato **Ciuchino Camper Level** (prima: «Ciuchino Level»). **L'app non è cambiata di un byte** (stesso SHA-256, stessi 560.461 byte, stessi 7 file in `release/`); sono cambiati il nome della cartella, dello ZIP, del file ufficiale e delle copie in `archivio/`, alcuni strumenti e test, e i documenti (§10, n. 34, 36 e 37; §11, n. 31; §12; §13, n. 16). **Dentro l'app niente è stato rinominato** (§10, n. 36; lo fa la V1.4, n. 38). Per riprendere il lavoro in una nuova chat: `RIPARTIRE_QUI.md`; la storia di tutte le versioni è in `STORICO_VERSIONI.md`; gli esiti delle prove in `docs/verifiche/`.

**Indice**
0. [Identità della versione](#0-identità-della-versione)
1. [Obiettivo e funzionamento dell'app](#1-obiettivo-e-funzionamento-dellapp)
2. [Architettura del software](#2-architettura-del-software)
3. [Modello matematico del livellamento](#3-modello-matematico-del-livellamento)
4. [I quattro punti di appoggio e i cunei](#4-i-quattro-punti-di-appoggio-e-i-cunei)
5. [Calibrazione e compensazione dell'inclinazione del telefono](#5-calibrazione-e-compensazione-dellinclinazione-del-telefono)
6. [Gestione dei sensori (telefono e IMU esterni)](#6-gestione-dei-sensori-telefono-e-imu-esterni)
7. [Bluetooth (BLE) e USB (Web Serial)](#7-bluetooth-ble-e-usb-web-serial)
8. [Rilevamento del movimento e stabilizzazione delle misure](#8-rilevamento-del-movimento-e-stabilizzazione-delle-misure)
9. [Funzioni già implementate](#9-funzioni-già-implementate)
10. [Problemi conosciuti e aspetti ancora da verificare](#10-problemi-conosciuti-e-aspetti-ancora-da-verificare)
11. [Decisioni progettuali da non cambiare senza una motivazione](#11-decisioni-progettuali-da-non-cambiare-senza-una-motivazione)
12. [Test e verifiche](#12-test-e-verifiche)
13. [Come modificare il progetto in sicurezza](#13-come-modificare-il-progetto-in-sicurezza)
14. [Glossario](#14-glossario)

---

## 0. Identità della versione

| | |
|---|---|
| Nome del progetto | **Donkey Level** (dal 2026-12-06, V1.4). Dentro l'app, con la lingua italiana, si legge **«Ciuchino Level»**; con l'inglese «Donkey Level»; dove il nome non si traduce (nome dell'app installata, titolo della pagina) «Donkey Level». Prima: **Ciuchino Camper Level** (il nome del progetto il 2026-12-05/06, mai dentro l'app) e, fino alla V1.3.3 consegnata prima, **Ciuchino Level**, il soprannome dato dall'utente (un asinello con una livella, che è anche l'icona dell'app). I nomi dei file sono cambiati di conseguenza (`CiuchinoLevel_…` → `CiuchinoCamperLevel_…` → `DonkeyLevel_…`; tabella in `STORICO_VERSIONI.md`, §3) |
| Nome dentro l'app e sul telefono | **Dalla V1.4:** intestazione, piè di pagina, pulsante «Ti piace…?» e titolo del menu «Condividi» dicono **«Ciuchino Level»** con la lingua italiana e **«Donkey Level»** con l'inglese (voce `'Ciuchino Level': 'Donkey Level'` del dizionario `EN`); il titolo della pagina (`<title>`, scheda del browser) e il nome e nome breve del manifest (la scritta sotto l'icona dell'app installata) sono **«Donkey Level»**: non si traducono. Fino alla V1.3.3 erano **«Camper in Piano»** (nome breve «In Piano»). Sono la stessa app (§10, n. 38) |
| **Stato** | **V1.4: NON dichiarata stabile.** È la V1.3.3 con i soli nomi cambiati (provato byte per byte: `tools/verify-rename.mjs`), ma le prove complete non sono state rifatte (§10, n. 38; §12; `docs/verifiche/2026-12-06_V1.4.md`). **Ultima versione stabile: la V1.3.3** (chiusura chiesta il 2026-12-05 sera, conclusa il 2026-12-06 dopo le prove; prove rifatte tutte alla chiusura, §10, n. 34). La V1.4 non si modifica: ogni cambiamento dell'app è una **nuova versione**, preparata in una **cartella nuova** copiando questa (§11, n. 31; come riprendere: `RIPARTIRE_QUI.md`) |
| Versione ufficiale | **V1.4** (2026-12-06) = la V1.3.3 stabile con **soltanto i nomi cambiati** (richiesta dell'utente: «rinominiamo il prodotto, l'app e tutti i riferimenti anche dentro le schermate in Donkey Level»). Dodici sostituzioni di testo: otto in `src/template.html` (il `<title>`, il `<h1>`, il piè di pagina nell'HTML e la sua voce inglese, la voce `EN` del nome più quella del pulsante «Ti piace…?», il titolo del menu «Condividi» in `shareApp` e due commenti che avvertono di non rinominare i nomi interni), due nel manifest (`name` e `short_name`) e due nel service worker (un commento e il nome della cache, `donkey-level-v1.4`); la prova che non c'è **altro** è `node tools/verify-rename.mjs` (§12). I blocchi `CORE`, `PARSERS`, `BRAY`, `PWA`, `SETTINGS` e `PLATFORM` sono identici, byte per byte, a quelli della V1.3.3; il blocco `I18N` ha **una voce in più** (378). **Non cambiano:** i nomi interni (riga «Nomi interni» qui sotto), `SHARE_URL`, `start_url` e `scope` (`./`), l'assenza di `id` nel manifest e le quattro icone. **Nessun codice di aggiornamento** (§11, n. 28) |
| La V1.3.3 (stabile) | **V1.3.3** (2026-12-05) = la V1.3.2 + **il nuovo link PayPal** e **il popup dell'asino su iPhone e iPad**. Il link di «Dona con PayPal» (`#donateBtn`, nell'HTML) è quello nuovo dell'utente, con il titolo della donazione in cinque lingue (§10, n. 33). All'avvio `init()` chiama `isAppleMobile(navigator.userAgent, navigator.platform, navigator.maxTouchPoints)` (nuovo blocco puro `PLATFORM`): se il telefono è un **iPhone, un iPod o un iPad** (anche l'iPad che si presenta come un Mac, riconosciuto dallo schermo a tocco) compare `#iosGate`, a tutto schermo, con l'immagine dell'asino con gli occhiali da sole («Sorry, I only work with Android!»; costante `DONKEY_B64`, segnaposto `__DONKEY_B64__` della build): l'app sotto (`#app`) resta visibile, scurita e sfocata, ma è `inert` e `aria-hidden`; il popup **non si chiude**; toccando l'asino parte il raglio (`showIosGate`). Con `#iphone` in fondo all'indirizzo il popup compare anche su Android e sul computer (anteprima: §10, n. 35). **Nient'altro cambia**: i blocchi `CORE`, `PARSERS`, `BRAY`, `PWA` e `SETTINGS` sono identici, byte per byte, a quelli della V1.3.2; il blocco `I18N` cambia solo per il piè di pagina e per una voce nuova; `const IOS` (segno dei sensori e permesso su iOS) non è stato toccato. **Nessun codice di aggiornamento** (§11, n. 28). Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.3.3.html` (560.461 byte, SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`); dice «Camper in Piano · versione 1.3.3» nel piè di pagina. È l'**ultima versione stabile** (prove rifatte tutte: §10, n. 34) |
| La V1.3.2 | È la V1.3.1 + **due scelte** dietro il pulsante in fondo a Impostazioni: «Ti piace Ciuchino Level?» (`#supportBtn`) apre «Dona con PayPal» (`#donateBtn`, a sinistra) e «Dillo ad un amico!» (`#shareBtn`, a destra); funzione `toggleSupport`. Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.3.2.html` (402.771 byte, SHA-256 `eb659bbf496411196c6e457b82550233de57b13855e62b799f073892e389a232`); dice «versione 1.3.2» nel piè di pagina e ha il link PayPal con il titolo «Thank you for your…» (§10, n. 30) |
| La V1.3.1 | È la V1.3 + **un solo pulsante** in Impostazioni, sopra la riga della versione: «Ti piace Ciuchino? Dillo ad un amico!» (`#shareBtn`, `shareApp`, `SHARE_URL`), che manda il link `https://tlprogames-blip.github.io/App_Livella_Pva_V2/` con il menu «Condividi» del telefono (`navigator.share`) e, se il menu non c'è o non si apre, lo copia negli appunti o lo scrive a schermo. **Nient'altro cambia** (richiesta dell'utente: «Non toccare null'altro nel codice»): i blocchi `CORE`, `PARSERS`, `BRAY`, `PWA` e `SETTINGS` sono identici, byte per byte, a quelli della V1.3; le sole righe esistenti modificate sono il piè di pagina e la sua voce inglese, il nome della cache in `sw.js` e la versione in `package.json`; il resto è aggiunto (tre righe di stile, due elementi HTML, la funzione `shareApp`, il gestore del tocco, tre voci inglesi). **È una versione di prova**: serve a vedere se l'app installata si aggiorna da sola, con il meccanismo che c'era già (§10, n. 26). **Esito della prova**, riferito dall'utente il 2026-12-05: l'app installata sul telefono **si è aggiornata**; per vederlo ha dovuto **chiuderla** (e riaprirla); dopo quanto tempo non è stato misurato e non gli interessa (§10, n. 26). Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.3.1.html` (401.151 byte, SHA-256 `730681bdd307d0377ed3483ef4697432261c01eee353d03923092778824ecef6`); dice «versione 1.3.1» nel piè di pagina |
| La V1.3 | È la V1.2 con **domanda «da che parte ruoti il telefono?»** prima della vista orizzontale (che imposta «Parte alta del telefono verso»; tornando in verticale la parte alta torna sempre verso la cabina), **conferma prima di salvare la tolleranza** («Salva» / «Non salvare») e **tolleranza predefinita 0,7°** (con passaggio dei dati che avevano ancora il vecchio 0,6°). I blocchi `CORE`, `PARSERS`, `BRAY` e `PWA` sono identici, byte per byte, a quelli della V1.2: `computeLifts` e tutto il calcolo dei consigli non cambiano. Cambia il dizionario `I18N` (sette voci in più) e nasce un blocco puro in più, `SETTINGS` (valori predefiniti e passaggio dei dati). Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.3.html` (399.937 byte, SHA-256 `7e768b9920fcb03fa62d165eaa8a85b4d0aee98133093a9a9745348c9d94b964`); dice «versione 1.3» nel piè di pagina |
| La V1.2 | È la V1.1 con **neon rosso/arancione** (regola «non è possibile mettere in piano»), **icona per lo schermo intero in orizzontale** e **scelta della lingua**, del 2026-12-05. Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.2.html` (390.619 byte, SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`); dice «versione 1.2» nel piè di pagina |
| La V1.1 | È la V1.0 con due modelli di cunei in più (Fiamma Level Up Jumbo e Premium), del 2026-12-04. Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.1.html` (338.119 byte, SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`); dice «versione 1.1» nel piè di pagina |
| La V1.0 | È la «build interna 7» congelata il 2026-12-01, per la quale non era stata cambiata nemmeno una riga dell'app. Il suo file ufficiale è conservato **intatto** in `archivio/DonkeyLevel_V1.0.html` (337.656 byte, SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`); dice ancora «versione 7» nel piè di pagina |
| Etichette di versione | Il piè di pagina dell'app dice «Ciuchino Level · versione 1.4» (in inglese «Donkey Level · version 1.4») e la cache del service worker si chiama `donkey-level-v1.4` (V1.3.3: «Camper in Piano · versione 1.3.3» e `camper-in-piano-v1.3.3`; V1.3.2: «1.3.2» e `camper-in-piano-v1.3.2`; V1.3.1: «1.3.1» e `camper-in-piano-v1.3.1`; V1.3: «1.3» e `camper-in-piano-v1.3`; V1.2: «1.2» e `camper-in-piano-v1.2`; V1.1: «1.1» e `camper-in-piano-v1.1`; V1.0: «7» e `camper-in-piano-v7`, §10, n. 11) |
| **File ufficiale** | **`DonkeyLevel_V1.4.html`** (560.763 byte, SHA-256 `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967`); identico, byte per byte, a `release/index.html` |
| Pacchetto da pubblicare | `release/` (7 file; `release/index.html` è identico, byte per byte, al file ufficiale) |
| Piattaforma di riferimento | Chrome su Android (Pixel 9 Pro XL dell'utente), con la pagina servita da **https** |
| Lingua | L'interfaccia è in **italiano** (di partenza) e in **inglese** (a scelta in Impostazioni, §2 «Lingua»); commenti nel codice e documenti sono in **italiano** |
| Nomi interni da NON rinominare (nessuna delle rinomine li ha toccati, nemmeno quella della V1.4) | `camper-in-piano.v1` (chiave del salvataggio nel telefono) e `camper-in-piano` (campo `app` della copia di sicurezza): cambiarli fa «perdere» i piani già salvati sul telefono dell'utente. Il nome della **cache** (`donkey-level-v1.4`) invece si cambia a ogni versione, di proposito, e **anche il suo prefisso si può cambiare** (nella V1.4 è passato da `camper-in-piano-` a `donkey-level-`): al primo avvio il service worker cancella le memorie con un altro nome (la vecchia `camper-in-piano-v1.3.3`) e scarica l'app nuova; i dati dell'utente (`localStorage`) non si toccano (provato: `tests/ui/upgrade_from_1_3_3.py`) |
| Cronologia | `CHANGELOG.md` (V1.4, V1.3.3 stabile, V1.3.3, V1.3.2, V1.3.1, V1.3, V1.2, V1.1, V1.0 e la storia precedente, ricostruita) e `STORICO_VERSIONI.md` (tutte le versioni in una tabella, con impronte e nomi dei file) |

Come si controlla che nulla sia cambiato: `node tools/verify-release.mjs` (ricalcola gli SHA-256 e li confronta con `SHA256SUMS.txt`) e
`node tools/build.mjs --check` (ricostruisce l'app dai sorgenti e la confronta, byte per byte, con `release/`). Per la V1.4 anche `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3`: la V1.4 deve coincidere, byte per byte, con la V1.3.3 più le dodici sostituzioni di nome (§10, n. 38).

---

## 1. Obiettivo e funzionamento dell'app

**Problema.** Un camper parcheggiato su un terreno non in piano va messo in piano salendo con una o più ruote su dei **cunei**
(rampe a gradini, tipo Fiamma Level Up, Thule Levelers, Milenco Quattro 3). Servono due risposte: *quali ruote* salgono sui cunei
e *a che altezza*, senza tentativi a vuoto. L'app usa il telefono (o un sensore IMU esterno) come inclinometro e le calcola.

**Come si usa** (flusso reale):

1. *Una tantum*, in **Impostazioni**: la **lingua** (italiano o inglese; si parte sempre in italiano), passo e carreggiata del camper (predefiniti 330 e 170 cm), modello dei cunei (o gradino e altezza
   massima a mano), quanti cunei si hanno (**2 o 3**), tolleranza (predefinita ±0,7°; spostando il cursore l'app chiede se **salvare**), sorgente delle misure (telefono, Bluetooth, USB) e,
   per il telefono, **come è rivolta la sua parte alta** (cabina / destra / retro / sinistra; la imposta da sola anche la domanda dell'orizzontale, vedi sotto).
2. *Una tantum per ogni posto in cui si appoggia il telefono*, in **Piani**: con il camper già in piano (controllato con una livella a
   bolla) si tocca «Memorizza piano»: 3 secondi di attesa, 2 di misura. Nasce un *piano* (§5).
3. *Ogni volta che si parcheggia*, in **Livella**: l'app mostra beccheggio e rollio, una bolla, e un banner:
   «**Solleva N ruote**» con, per ogni ruota, i centimetri e il gradino del cuneo («7,0 cm · 2 gradini»), oppure «**Basta un cuneo**: ruota X»,
   oppure «**In piano**». Si sale sui cunei, l'app rilegge e aggiorna. Quando entrambi gli assi sono entro la tolleranza il banner diventa verde.
   **Se i cunei scelti non bastano** (sotto la ruota più bassa serve più del loro gradino più alto **+ 15 cm**) il banner diventa **rosso** e dice «**Non è possibile mettere in piano**»: né ruote né centimetri (§3.9).
   Dietro il disegno del camper si accende il **neon**: rosso e lento se non è possibile, arancione e molto lento se si può migliorare con i cunei, spento in piano.
4. Facoltativi: bip e vibrazione che accelerano avvicinandosi al piano; **raglio dell'asinello** dopo 4 secondi di bolla verde costante;
   schermo sempre acceso; vista **orizzontale a schermo fisso** per un monitor in cast (da Impostazioni o con l'**icona** in alto a destra del disegno): con il telefono come sensore l'app chiede prima
   «**Da che parte ruoti il telefono?**» (A sinistra / A destra / Annulla) e cambia «Parte alta del telefono verso»; tornando in verticale la parte alta torna sempre su **Cabina**; installazione come app (PWA) e uso senza rete.

**Schede dell'app:** *Livella* (bolla, ruote, elenco dei cunei), *Piani* (memorizzare, scegliere, rinominare, eliminare, copia di sicurezza),
*Impostazioni* (lingua, visualizzazione, installa come app, il tuo camper, cunei, sensore, uso, raglio, simulazione, diagnostica, ripristino e, in fondo, dalla V1.3.1, il pulsante di condivisione, che dalla V1.3.2 è «Ti piace Ciuchino Level?» e apre le due scelte «Dona con PayPal» e «Dillo ad un amico!»).

**Solo Android (V1.3.3).** Su **iPhone e iPad** l'app non si usa: all'avvio compare, a tutto schermo, l'asino con gli occhiali da sole («Sorry, I only work with Android!»); l'app resta visibile sotto, scurita e ferma; toccando l'asino si sente il raglio. Non c'è modo di chiuderlo (§2, «Popup dell'asino per iPhone e iPad»; §10, n. 32–35).

**Valori predefiniti** (`DEFAULTS`, `EXT_DEFAULTS` nel codice): passo 330 cm · carreggiata 170 cm · modello cunei «personalizzato» con
gradino 2,5 cm e altezza massima 10 cm · 3 cunei · tolleranza 0,7° (0,6° fino alla V1.2) · bip off · raglio off · schermo acceso on · vista verticale · lingua italiana (`lang: 'it'`) ·
sensore esterno: profilo «testo», 115200 baud, asse X verso «avanti», asse Z verso «su», unità automatica.

---

## 2. Architettura del software

**Un solo file HTML**, nessuna libreria, nessuna rete in funzione. Tutto sta in `src/template.html` (circa 3.170 righe): CSS in `<style>`,
HTML delle tre schede, e **un solo `<script>`** che contiene una funzione che si esegue subito (IIFE, `'use strict'`).

**Costruzione (`tools/build.mjs`).** Il template contiene quattro segnaposto che la build sostituisce:

| Segnaposto | Sostituito con |
|---|---|
| `/*__FONTS__*/` | i tre caratteri (Barlow 400 e 600, Barlow Condensed 700, solo latino) in base64 dentro `@font-face` |
| `<!--__ICON__-->` | la favicon 64 px in base64 e il collegamento `apple-touch-icon` a `icon-maskable-512.png` |
| `__BRAY_B64__` | il file mp3 del raglio in base64 |
| `__DONKEY_B64__` | **(V1.3.3)** l'immagine dell'asino del popup per iPhone e iPad (`src/assets/ciuchino-android.webp`, WebP con trasparenza, 720×733, 114.820 byte) in base64 |

L'output (`build/`, o `release/` quando si pubblica) è: `index.html` (autosufficiente), `sw.js`, `manifest.webmanifest`, 4 icone PNG.
La build è **riproducibile**: dagli stessi sorgenti esce lo stesso file, byte per byte.

**Blocchi di logica pura, delimitati da marcatori.** I test Node li estraggono dal file finito con un'espressione regolare e li eseguono
con `new Function`, senza browser. Per questo non devono toccare il DOM:

| Marcatori | Contenuto |
|---|---|
| `// ==== CORE START/END ====` | assi, mappatura sensore→camper, piano memorizzato, angoli, modelli di cunei, `computeLifts`, `windowStats`, e dalla V1.2 il neon (`NEON_MARGIN`, `NEON_HYST`, `neonNeed`, `neonKind`) |
| `// ==== PARSERS START/END ====` | lettura dei byte dei sensori esterni: testo, WitMotion, personalizzato |
| `// ==== I18N START/END ====` | **(V1.2)** il dizionario inglese `EN`: un oggetto «testo italiano → testo inglese» (378 voci; 377 nella V1.3.3, 376 nella V1.3.2, 374 nella V1.3.1, 371 nella V1.3, 364 nella V1.2). Nessun accesso al DOM |
| `// ==== SETTINGS START/END ====` | **(V1.3)** `DEFAULTS` (valori predefiniti, tolleranza 0,7°), `OLD_TOL` (il vecchio predefinito 0,6°), `DATA_VER` (versione dei dati salvati, 1), `PORTRAIT_ORIENT` (`'front'`, la parte alta verso la cabina), `landOrient` (risposta della domanda → `'left'`/`'right'`/`null`), `migrateTol` (passaggio dal vecchio predefinito). Nessun accesso al DOM |
| `// ==== PLATFORM START/END ====` | **(V1.3.3)** `isAppleMobile(ua, platform, touchPoints)`: dice se il telefono che apre l'app è un iPhone, un iPod o un iPad (anche l'iPad che si presenta come un Mac: «Macintosh» o `MacIntel` con più di un punto di contatto); un user agent con «Android» non lo è mai. Nessun accesso al DOM |
| `// ==== BRAY START/END ====` | `makeBrayTimer`: il conteggio dei 4 secondi (senza audio) |
| `// ==== PWA START/END ====` | `pwaReadManifest`: legge il manifest e dice cosa non va per l'installazione |

**Ordine del codice** (righe approssimative di `src/template.html`; sono quelle della V1.3.3: nella V1.4, che ha tre righe in più, le righe dopo la 1275 della V1.3.3 stanno 1 più in basso, dopo la 1523 stanno 2 più in basso e dopo la 2188 stanno 3 più in basso):

| Righe | Sezione |
|---|---|
| 157–161 | CSS del pulsante «Ti piace Ciuchino Level?» e delle due scelte (`#shareMsg:empty`, `#shareMsg`, `#supportBtn`, `#donateBtn` e `#shareBtn` insieme, `#supportRow` e `#supportRow .btn`) — V1.3.1 e V1.3.2 |
| 220–229 | CSS delle domande al centro dello schermo (`.dlg`, `.dlgcard`, `.dlgbtns`) — V1.3 |
| 230–243 | CSS del popup dell'asino per iPhone e iPad (`.iosgate`, `.iosdonkey`, `donkeyIn`, `donkeyHop`) — V1.3.3 |
| 302–332 | CSS del neon (`#neon`, `@keyframes neon-red` e `neon-orange`) |
| 628–633 | HTML della scheda Impostazioni, in fondo: **pulsante «Ti piace Ciuchino Level?» (`#supportBtn`), le due scelte (`#supportRow`: il collegamento «Dona con PayPal», `#donateBtn`, con il link PayPal, e il pulsante «Dillo ad un amico!», `#shareBtn`) e il messaggio (`#shareMsg`)**, poi la riga della versione — V1.3.1 e V1.3.2 |
| 651–657 | HTML della finestra delle domande (`#dlg`) — V1.3 |
| 658–660 | HTML del popup dell'asino (`#iosGate`, il pulsante `#iosDonkey`, l'immagine `#iosImg`), poi `#insetProbe` e il `<script>` — V1.3.3 |
| 667–928 | CORE (matematica); in coda `NEON_MARGIN`, `neonNeed`, `neonKind` |
| 930–1043 | PARSERS |
| 1045–1467 | Lingua: `LANGS`, `LANG_NAME`, `LOCALE`, il dizionario `EN` (blocco I18N, 1052–1445), `t`, `M`, `msgText`, `noteText` |
| 1469–1623 | utilità (`setLocale`, `dec`, …), costanti delle sorgenti e dei profili, **blocco PLATFORM (1491–1501, V1.3.3)**, **blocco SETTINGS (1526–1538)**, salvataggio (`load`, `save`, `sanitize*`) |
| 1624–1941 | ingresso delle misure (`pushSample`), sensori del telefono, simulazione, diagnosi «nessun dato»; sensori esterni: Bluetooth (`ble*`), USB (`serial*`), scelta della sorgente |
| 1942–2113 | interfaccia di orientamento (`renderOrient`), sorgente, elenco dei piani |
| 2114–2155 | **finestra delle domande: `openDialog`** — V1.3 |
| 2156–2335 | memorizzare un piano (`capturePlane`); copia di sicurezza (`exportData`, `importBackup`); **condividi: `SHARE_URL`, `shareApp` (2213–2224, V1.3.1)**; **dona o condividi: `toggleSupport` (2226–2235, V1.3.2)**; **popup dell’asino: `DONKEY_B64`, `showIosGate` (2237–2259, V1.3.3)**; impostazioni (`bindNum`, **tolleranza da confermare: `showTol`, `tolRevert`, `askTol` (2272–2289)**, `renderWedgeUI`, `initSettings`) |
| 2337–2415 | BRAY e PWA (blocchi puri) |
| 2417–2632 | pannello «Installa come app» (`appRunChecks`, `appRender`, `initApp`); schermo acceso, bip, raglio (audio) |
| 2633–2887 | disegno: neon (`setNeon`, `neonUpdate`), `miniCar`, `renderLifts`, `setBanner`, `renderCore` (il cuore dell'interfaccia), `render`, `updateDiag` |
| 2888–3005 | vista orizzontale a schermo fisso: `landLayout`, `enterFull`, `leaveFull`, `applyView`, `setView` (**riporta la parte alta a Cabina tornando in verticale**), **`askLand`, `requestView`** |
| 3006–3058 | cambio lingua: `registerStatic`, `translateStatic`, `renderLangUI`, `applyLang`, `setLang` |
| 3059–3166 | `init()`: collega tutto e avvia il ciclo di disegno; **il controllo iPhone/iPad, che mostra il popup, è la terza istruzione (riga 3063, V1.3.3)** |

**Flusso dei dati** (uguale per qualunque sorgente):

```
sensore (telefono | BLE | USB)
   │  byte → parser → {a:[x,y,z]} m/s²          (solo per i sensori esterni)
   ▼
pushSample(a, t, lin, src)   scarta se |a| fuori da 4–16 m/s²; normalizza; tiene 3,5 s di campioni in `buf`
   ▼
windowStats(buf, now, finestra)   media (direzione), dispersione, accelerazione lineare, età
   ▼
chassisUp(g, montaggio, piano)    «vettore su» u nel riferimento del camper, corretto con il piano memorizzato
   ▼
computeLifts(u, impostazioni, consiglio precedente)   angoli, ruote da alzare, centimetri, gradini
   ▼
renderCore()   bolla, banner, ruote, elenco, avvisi, bip, raglio   (richiamato dal ciclo di disegno ogni ~90 ms)
```

**Stato.** `S` = `{ settings, planes, planeId, orient, src, ext }` è l'unica parte salvata (`localStorage`, chiave `camper-in-piano.v1`; dalla V1.3 il salvataggio ha in più `dv`, la versione dei dati, ora 1).
Tutto il resto (`buf`, `sensor`, `sim`, `ext`, `perm`…) è temporaneo. Ogni dato letto dal salvataggio o importato passa da
`sanitizeSettings`, `sanitizePlane`, `sanitizeExt`, che riportano i valori ai limiti ammessi (passo 150–700 cm, carreggiata 100–300,
gradino 0–15, altezza massima 1–40, tolleranza 0,2–2°, lingua `it` o `en`…). Impostazioni vecchie: `wedges = 4` (build 6) vale 3.
**Copia di sicurezza**: testo JSON `{ app:'camper-in-piano', v:2, dv, settings, planes, ext }` da copiare/incollare nell'app (`dv` dalla V1.3).

**Ciclo di disegno.** `requestAnimationFrame` chiama `render()` al massimo ogni 90 ms (≈11 volte al secondo). Gli elementi si aggiornano
solo se il testo cambia (`setText`) e l'elenco dei cunei solo se cambia la sua «firma» (`liftSig`).

**Neon (V1.2).** Un'immagine SVG, `#neon`, sta dietro il disegno del camper (stessa cella della griglia: non occupa spazio, `pointer-events: none`, `z-index: -1`). Viene disegnata una sola volta: un alone di luce radiale che illumina lo sfondo, due aloni sfumati (sfocatura 13 e 4,5), un tubo e un'anima chiara
che seguono il contorno del camper (cabina, corpo e quattro ruote in un solo percorso, `#nShape`); dell'animazione CSS cambia solo l'**opacità** (`neon-red` 2,4 s, `neon-orange` 5,2 s), quindi costa quasi nulla. `renderCore` calcola `neonKind(...)` a ogni disegno; `neonUpdate` decide quando cambiare la luce (§8) e `setNeon` la accende,
la cambia o la spegne con una dissolvenza di 0,6 s (`Element.animate`, che parte dall'opacità di quel momento). Il disegno del camper (`#rig`) ha `data-state` = `level` / `lift` / `stop`; con `stop` le quattro ruote restano senza numeri.
Con «riduci movimento» attivo nel telefono (`prefers-reduced-motion`) l'animazione non parte e la luce resta fissa. Nella vista orizzontale lo stesso livello copre tutto il palco.

**Icona dello schermo intero in orizzontale (V1.2).** `#goLandBtn`, in alto a destra del disegno (`.fig`), 44 × 44 px, nascosto con `html[data-view="land"]`; il suo ascoltatore chiama `requestView('land')` (V1.2: `setView('land', true)`), la stessa funzione di Impostazioni › Visualizzazione › *Orizzontale fisso*
(vista fissa, schermo intero, blocco in orizzontale, se il browser li concede).

**Domanda sul lato di rotazione (V1.3).** `requestView(v)` è l'unica porta d'ingresso verso la vista orizzontale con un tocco (icona e segmento *Orizzontale fisso*): se `v === 'land'` e non si è già in orizzontale chiama `askLand()`, altrimenti `setView(v, true)`.
`askLand()`: con una sorgente esterna (`S.src !== 'phone'`) passa subito a `setView('land', true)`; con il telefono apre `openDialog` («Da che parte ruoti il telefono?», pulsanti **A sinistra** `left`, **A destra** `right`, **Annulla** `cancel`).
`landOrient(risposta)` (blocco `SETTINGS`) dà `'left'`, `'right'` o `null`: con `null` (annulla, Esc, tocco fuori) non succede niente; altrimenti `S.orient` diventa quel valore (`renderOrient()`) e solo dopo parte `setView('land', true)` (vista fissa, schermo intero, `screen.orientation.lock('landscape')`, che resta **generico**).
Nel senso inverso, `setView('portrait', …)` riporta `S.orient` a `PORTRAIT_ORIENT` (`'front'`, Cabina) quando si passa dall'orizzontale al verticale con il telefono come sensore; lo fanno «Verticale» (`#exitLandBtn`) e «Torna a verticale» (`#rotExit`). Non lo fanno il riavvio, il ripristino di una copia di sicurezza né un sensore esterno.
`#exitLandBtn` e `#rotExit` chiamano ancora `setView('portrait', true)` direttamente.

**Finestra delle domande (V1.3).** `openDialog({ title, text, buttons: [{ value, label, alt?, wide?, icon? }], cancel, focus })` restituisce una `Promise` con il `value` del pulsante toccato (o `cancel` per Esc e tocco fuori). Una domanda alla volta (`dlgOpen`): se una seconda arriva mentre una è aperta vale subito «annulla».
Il codice HTML è fisso (`#dlg` > `.dlgcard`, `role="dialog"`, `aria-modal`, `aria-labelledby`, `aria-describedby`) e i pulsanti si creano a ogni apertura. Mentre è aperta `#app` è `inert`, il listener di tastiera (in fase di cattura) chiude con Esc e tiene Tab dentro la finestra, il tocco sullo sfondo vale «annulla» solo dopo 500 ms (il tocco che ha aperto la domanda non deve chiuderla),
il fuoco parte sul pulsante `focus` (o sul primo) e alla chiusura torna dov'era. `.dlg` ha `touch-action: none` e `.dlgcard` `overscroll-behavior: contain` e `touch-action: pan-y`: trascinando il dito la pagina sotto non scorre (§10, n. 22). Colori dal tema (`--panel`, `--ink`), pulsanti da almeno 56 px, funziona in chiaro e in scuro.

**Tolleranza da confermare e valore predefinito (V1.3).** Il cursore `#fTol` (0,2–2°, passo 0,1) non salva più a ogni `input`: durante il trascinamento `showTol` mostra il valore in `#fTolOut` e basta. All'evento `change` parte un timer di 350 ms (`tolTimer`, rimesso a zero a ogni nuovo `change`, quindi più spostamenti o più frecce da tastiera fanno una domanda sola);
allo scadere `askTol` apre `openDialog` («Salvare la nuova tolleranza?», «Da ±{from}° a ±{to}°…», **Non salvare** `no` — preselezionato e valore di annulla — e **Salva** `yes`). Solo `yes` scrive `S.settings.tol`, salva e ridisegna; in ogni caso `tolRevert()` rimette cursore e valore su `S.settings.tol`.
Se il nuovo valore è uguale al vecchio, o la scheda Impostazioni non è più visibile, non si chiede niente; `showTab` annulla subito un cambio ancora in attesa (`tolRevert`).
`DEFAULTS.tol` è **0,7**. `load()` e `importBackup()` applicano `migrateTol(tol, dv)`: se `dv` non è un numero ≥ `DATA_VER` (dati scritti dalla V1.2 o prima) e la tolleranza è **esattamente** `OLD_TOL` (0,6) diventa 0,7; qualunque altro valore resta com'è. `save()` ed `exportData()` scrivono `dv: DATA_VER`, quindi da quel momento uno 0,6° scelto a mano non si tocca più.

**Popup dell'asino per iPhone e iPad (V1.3.3).** In `init()`, subito dopo aver letto la lingua, `isAppleMobile(navigator.userAgent, navigator.platform, navigator.maxTouchPoints)` (blocco `PLATFORM`) decide se il telefono è un iPhone, un iPod o un iPad: l'user agent contiene `iPhone`, `iPad` o `iPod`; oppure — l'iPad con iPadOS 13 o più recente si presenta come un Mac — contiene «Macintosh» (o la piattaforma è `MacIntel`) **e** i punti di contatto sono più di uno (`maxTouchPoints > 1`: un Mac vero non ha lo schermo a tocco). Un user agent con «Android» non è **mai** un iPhone, qualunque altra parola contenga: il controllo viene per primo. Se la risposta è sì, o se l'indirizzo finisce con **`#iphone`** (un'anteprima per vedere il popup su Android o sul computer), `showIosGate()` lo mostra.
`#iosGate` è un `div` a tutto schermo (`position: fixed; inset: 0; z-index: 60`, `hidden` di partenza, `role="alertdialog"`, `aria-modal`) con velo `rgba(8,14,11,.6)`, sfocatura di 2 px, `touch-action: none` e `overscroll-behavior: none`; dentro c'è **un solo pulsante**, `#iosDonkey`, con l'immagine `#iosImg` (720×733). L'immagine non è nell'HTML: `showIosGate` imposta `src` = `data:image/webp;base64,` + `DONKEY_B64` solo quando il popup compare, quindi su Android il browser non la decodifica (nel file resta come testo, circa 153 KB). Il CSS calcola la larghezza del pulsante dall'altezza che si vede davvero (`--gate-h` = `window.innerHeight`, aggiornata a `resize` e `orientationchange`; al massimo 560 px, margini di sicurezza compresi), così il pulsante ha la forma dell'immagine e sta sempre nello schermo, anche con la barra di Safari che cambia.
**L'app sotto resta visibile ma ferma:** `#app` diventa `inert` (nessun tocco, nessuna tastiera, nessun lettore di schermo) e `aria-hidden="true"`, e il velo la copre tutta. Il popup **non si chiude**: nessun pulsante, nessun Esc, nessun tocco fuori; un ascoltatore di `keydown` (in fase di cattura) riporta Tab sull'asino. Un tocco sull'asino (o Invio e Spazio) lo fa saltellare (classe `hop`, `donkeyHop`, solo se `prefers-reduced-motion` lo permette) e suona il raglio con le stesse funzioni di «Ascolta il raglio»: `ensureAudio()`, `loadBray()`, `actx.resume()`, `playBray()`. Prima, `navigator.audioSession.type = 'playback'` (in `try`, Safari 16.4 e successivi) serve a far sentire il raglio anche con l'interruttore del silenzioso: **non provato** (§10, n. 32). Niente si salva: a ogni apertura il popup ricompare. Il codice dell'app per iOS (`IOS`: segno dei sensori, permesso del movimento) è rimasto com'era, ma da iPhone e iPad non ci si arriva.

**Lingua (V1.2).** Il testo **italiano è la chiave**: `t('Solleva {n} ruote', { n: 2 })` restituisce, in italiano, la stessa stringa (con i `{segnaposto}` riempiti); in inglese cerca la chiave in `EN` e, se manca, restituisce l'italiano e la annota in `window.__i18nMiss` (la leggono i test).
`M(chiave, parametri)` crea un messaggio da conservare e tradurre dopo (`msgText` lo traduce al momento di mostrarlo): serve per i messaggi di stato che restano a lungo (errori del Bluetooth, della porta USB). I blocchi `PARSERS`, `BRAY` e `PWA` restano in italiano, byte per byte come nella V1.1:
le loro note arrivano all'interfaccia e `noteText` le traduce. La pagina HTML fissa si traduce con `registerStatic()` (ricorda i testi originali di ogni nodo di testo e degli attributi `aria-label`, `placeholder` e `title`) e `translateStatic()` (li sostituisce o li ripristina).
`setLang(l)` salva `settings.lang`, aggiorna `<html lang>`, ricostruisce le liste disegnate dal codice e ridisegna: senza ricaricare la pagina. I numeri usano `dec()` (virgola in italiano, punto in inglese) e `LOCALE` per date e ore (`it-IT`, `en-GB`).
Si parte **sempre in italiano**: non si legge `navigator.language`. «Ripristina impostazioni» e il ripristino di una copia di sicurezza non toccano la lingua (come già la vista).

**Il nome del prodotto (V1.4).** Dentro l'app il nome è il testo italiano **«Ciuchino Level»**, tradotto come ogni altro testo: il `<h1>` e la riga del piè di pagina (nell'HTML, tradotti da `translateStatic()`), il pulsante `#supportBtn` e il titolo del menu «Condividi» (`t('Ciuchino Level')` in `shareApp`); in `EN` ci sono la voce `'Ciuchino Level': 'Donkey Level'` e quelle che lo contengono (il piè di pagina e «Ti piace Ciuchino Level?» → «Like Donkey Level?»). Il `<title>` della pagina e il manifest (`name`, `short_name`) hanno **un solo testo**: non si traducono e dicono **«Donkey Level»** (`document.title` non cambia con la lingua). I due nomi interni (`LS_KEY = 'camper-in-piano.v1'` e il campo `app` di `exportData`) hanno un commento che avverte di non rinominarli (§0, §11, n. 32).

**PWA.** `manifest.webmanifest`: `name` e `short_name` «Donkey Level» (dalla V1.4; prima «Camper in Piano» e «In Piano»), `display: standalone`, `start_url`/`scope` `./`, `orientation: any`, colori `#EDF1EC`/`#16221C`, quattro icone
(«any» e «maskable», 192 e 512). `sw.js`: all'installazione mette in cache `./`, `./index.html`, `./manifest.webmanifest` (il resto, icone comprese, alla
prima richiesta); poi risponde dalla cache e intanto scarica la versione nuova per la volta dopo (*stale-while-revalidate*); ignora le
richieste ad altri siti. Si registra solo se la pagina è servita da `http(s)`. I percorsi sono tutti **relativi**, per funzionare anche in una sottocartella
(GitHub Pages di tipo «progetto»). Per forzare l'aggiornamento su tutti i telefoni si cambia il nome `CACHE` in `sw.js`. Dalla V1.4 il nome comincia con `donkey-level-` (prima `camper-in-piano-`): il prefisso non conta, perché `activate` cancella ogni cache il cui nome è diverso da quello attuale.

---

## 3. Modello matematico del livellamento

### 3.1 Riferimenti e convenzioni

Riferimento del camper (destrorso): **X avanti** (verso la cabina), **Y a sinistra** (guardando avanti), **Z in alto**. Le ruote:
`FL` anteriore sinistra, `FR` anteriore destra, `RL` posteriore sinistra, `RR` posteriore destra. Destra e sinistra sono quelle che si vedono guidando.

```
          FRONTE (cabina) → X
        FL ┌────────┐ FR          Y è a sinistra
           │        │
           │        │
        RL └────────┘ RR
```

L'accelerometro a riposo misura la reazione alla gravità: un vettore che punta **in su**. L'app lavora sempre con il vettore «su» *normalizzato*
(lunghezza 1). Da quello:

```
u = (ux, uy, uz)         vettore «su» nel riferimento del camper (dopo piano e montaggio)
beccheggio  = asin(ux)   > 0: muso più alto            (tiltAngles)
rollio      = asin(uy)   > 0: lato sinistro più alto
```

### 3.2 Dal sensore al camper

* **Telefono** (`deviceToVehicle`). Assi del telefono: x verso il lato destro, y verso la parte alta, z fuori dallo schermo.
  Il telefono è appoggiato **a schermo in su**; «orient» dice dove punta la sua parte alta:

  | orient | camper = |
  |---|---|
  | `front` (cabina) | `[ y, −x, z ]` |
  | `rear` (retro) | `[ −y, x, z ]` |
  | `right` (destra) | `[ −x, −y, z ]` |
  | `left` (sinistra) | `[ x, y, z ]` |

  `vehicleToDevice` è l'inverso (serve alla simulazione). Un controllo fisico ne verifica tutte e quattro le versioni a 5° (test-core §2).
* **Sensore esterno** (`mountMatrix`). L'utente dichiara dove puntano l'asse X e l'asse Z del sensore (avanti/indietro/sinistra/destra/su/giù); devono
  essere perpendicolari. La matrice è `M = [dx, dy, dz]` con `dy = dz × dx`, e `camper = M · sensore`. Se gli assi non sono perpendicolari
  `mountMatrix` dà `null` e si usa «X avanti, Z su».

### 3.3 Quanto manca: P e R

Con passo `L` (wheelbase) e carreggiata `T` (track), in centimetri:

```
P = L · |ux|     differenza di quota davanti/dietro da recuperare   (= L·sin(beccheggio))
R = T · |uy|     differenza di quota fra i due lati da recuperare   (= T·sin(rollio))
```

Un asse con inclinazione **entro la tolleranza** non si corregge (`Pn = 0` o `Rn = 0` nei calcoli di «quanto manca»), ma P e R pieni restano
nel calcolo dell'errore residuo. Se **entrambi** sono entro la tolleranza → «in piano», nessun cuneo.

### 3.4 Come i cunei inclinano il camper (modello a sospensione cedevole)

Il camper appoggia sulle sospensioni: il suo assetto è il **piano che meglio approssima (minimi quadrati) le quote sotto le quattro ruote**.
Conseguenza: un cuneo alto `h` sotto **una sola** ruota inclina il camper di `h/2` **sia** nel beccheggio **sia** nel rollio; due cunei uguali
sotto le due ruote di un lato alzano quel lato di `h` (solo rollio). Questa è la scelta che permette «a volte basta un cuneo solo» (§11).

Se `c` è il cuneo sotto la ruota più bassa, `s` quello sotto la vicina **sullo stesso lato** e `e` quello sotto la vicina **allo stesso capo**
(la ruota opposta non si solleva mai), la correzione ottenuta è:

```
dr = (c + s − e) / 2      correzione del rollio    (cm di differenza fra i lati)
dp = (c + e − s) / 2      correzione del beccheggio (cm di differenza davanti/dietro)
```

### 3.5 Soluzione esatta

Imponendo `dr = R` e `dp = P`:

```
c = R + P                 sotto la ruota più bassa
s = max(0, R − P)         vicina sullo stesso lato (pesa di più il rollio)
e = max(0, P − R)         vicina allo stesso capo  (pesa di più il beccheggio)
```

* **Quale è la ruota più bassa:** capo = posteriore se `ux ≥ 0` (muso su), altrimenti anteriore; lato = destro se `uy ≥ 0` (sinistra su), altrimenti sinistro.
* **Mai più di due ruote**, e **mai la ruota opposta** alla più bassa.
* Se `R = P` (un angolo solo troppo basso, le altre tre pari) basta **un cuneo solo**, alto `2R`. Se `P = 0` o `R = 0` restano le due ruote di un lato (o di un capo), con la stessa altezza.

Esempio (passo 330, carreggiata 170; beccheggio 1°, rollio 0,5° verso destra-basso): `P = 5,759 cm`, `R = 1,484 cm` → `c = 7,243 cm` (ruota
posteriore destra), `e = 4,276 cm` (posteriore sinistra). Con rampa continua l'app propone **7,3** e **4,3 cm** (per eccesso al millimetro).

### 3.6 Dai valori esatti ai gradini veri (`computeLifts`)

I cunei non sono continui, quindi l'esattezza quasi non esiste. `computeLifts(u, cfg, prev)` prova **le combinazioni dei gradini a disposizione** e
sceglie quella con il **punteggio più basso**, misurato in *unità di tolleranza*. Con `tr = T·sin(tol)` e `tp = L·sin(tol)`:

```
err  = max( |R − dr| / tr ,  |P − dp| / tp )          inclinazione che resta dopo i cunei
sh   = max(0, (Rn − dr)/tr , (Pn − dp)/tp )           quanto «manca» (rialzo in meno del necessario), solo sugli assi da correggere
n    = numero di ruote con un cuneo (1…3)

costo = err
      + W_SHORT · sh                    2     un rialzo in meno pesa il triplo di uno in più (arrotondamento per eccesso)
      + W_WEDGE · n                     0,3   meno cunei, meglio
      + W_MARG  · max(0, err − MARGIN)  1·(err − 0,6)   restare oltre il 60% della tolleranza è «troppo vicino al limite»
      + W_OUT   · max(0, err − 1)       2     oltre la tolleranza costa il doppio
      + (err > FIT ? OUT_TIER : 0)      100   le combinazioni fuori tolleranza vengono dopo TUTTE le altre
```

(`FIT = 1 + 1e-9`, `SHORT_E = 0,1`: «corto» = manca più del 10% della tolleranza.)

* **Combinazioni provate** (`consider(c, s, e)`): per ogni gradino `c` sotto la ruota più bassa, `(c,0,0)`; se l'inclinazione è quasi su un asse solo
  (l'altro sotto mezza tolleranza) anche i due cunei uguali `(c,c,0)` o `(c,0,c)`; altrimenti tutte le coppie `(c,x,0)` e `(c,0,x)` con `x ≤ c`; e, **solo
  con un modello preimpostato e «3 cunei»**, anche le terne `(c,x,e)`. Il cuneo più alto sta sempre sotto la ruota più bassa.
* **Parità di punteggio:** meno cunei, poi `c` più alto, poi somma più piccola.
* **Memoria del consiglio (`prev`).** Se la combinazione data l'ultima volta è ancora fra quelle valide, entro la tolleranza e con costo ≤ migliore + 0,15,
  **si tiene la stessa**: i numeri non ballano quando la misura oscilla attorno a un confine fra due gradini. Effetto collaterale voluto: se due combinazioni sono quasi alla pari,
  resta quella apparsa per prima (§10, n. 7a).
* **Rampa continua** (gradino 0): le candidate sono il piano esatto `(R+P, |R−P|)`, il cuneo singolo `R+P` e il cuneo singolo `2·max(R,P)`, ognuna arrotondata per
  eccesso al millimetro (`roundUp1`) e accettata solo se non supera l'altezza massima.
* **Quando nessuna combinazione basta** (`best.err > FIT` **e** manca più di `SHORT_E`): si mostrano le **altezze esatte** `R+P`, `|R−P|`, ciascuna portata al gradino
  che basta (`liftFor`), oppure, se serve più del gradino più alto, l'altezza esatta per eccesso al millimetro con il segno `over` («oltre il cuneo, max X cm»).
  Il secondo cuneo non si propone se, senza di lui, `err1 + W_SHORT·sh1 < W_WEDGE` (non si fa comparire un cuneo in più per pochi millimetri).
* **Risultato:** `{ pitch, roll, lifts: {FL,FR,RL,RR: {raw, cm, steps, over}}, needed, level, fit }`. `raw` è il valore esatto, `cm` quello da usare,
  `steps` il numero del gradino (1 = primo…), `over` se supera il cuneo. `fit` (`{e, short}`) è calcolato ma **l'interfaccia non lo mostra** (§10).

### 3.7 Arrotondamento «per eccesso»

Regola dell'utente: *«Arrotondamento sempre per eccesso, per non suggerire un rialzo insufficiente.»* Implementazione:
* `liftFor(raw, levels, maxLift)`: il gradino **più basso che basta** (`l ≥ raw − LIFT_EPS`, con `LIFT_EPS = 1e-6` cm contro il rumore dei calcoli); mai uno insufficiente;
  `raw ≤ 1e-6` vale zero.
* `roundUp1(v) = ceil(v·10 − 1e-6)/10`: al millimetro, sempre in su (0,01 → 0,1; 0,1 → 0,1; 0,11 → 0,2).
* **Compromesso voluto, da conoscere:** fra due gradini l'app propone quello **più alto**. Scende al gradino sotto **solo se** (a) il camper resta comunque
  entro la tolleranza e (b) quello sopra lo farebbe sbandare molto di più dall'altra parte (circa più di 3 volte la mancanza). Quindi, su terreni casuali simulati,
  il 25–40% dei consigli lascia il camper **un po' corto ma ancora in tolleranza** (§10, n. 6; `node tools/study-advice.mjs` lo ricalcola).

### 3.8 Esempi calcolati con il codice della V1.0 (il calcolo è identico nella V1.1)

Passo 330, carreggiata 170, tolleranza 0,6° (`computeLifts`, nessuna memoria). *(0,6° era la tolleranza predefinita fino alla V1.2; dalla V1.3 è 0,7°: `computeLifts` non cambia, la tolleranza è un suo parametro. Gli esempi restano validi per 0,6°.)*

| Caso | Configurazione | Risultato |
|---|---|---|
| beccheggio 1,2°, rollio 0 (P = 6,91) | gradino 2,5 / max 10 | RL e RR **7,5 cm** (3 gradini); davanti a terra |
| beccheggio 1°, rollio 0 (P = 5,76) | Fiamma Level Up (4·7·10) | RL e RR **7 cm** (2 gradini) |
| beccheggio 1°, rollio 0,8° | Fiamma Level Up | RR **10 cm** (3 gradini) + RL **4 cm** (1 gradino) |
| beccheggio 1°, rollio 0,5° | rampa continua | RR **7,3 cm** + RL **4,3 cm** |
| ruota RL in una buca di 6 cm (P = R = 3) | gradino 2,5 / max 10 | **un solo cuneo**, sotto RL, **7,5 cm** (per eccesso: 5 non basterebbe) |
| ruota RL in una buca di 6 cm | Milenco Quattro 3 (4·9·13·17,8) | **un solo cuneo**, sotto RL, **9 cm** |
| beccheggio 0,7°, rollio 3,1° | Milenco, 3 cunei | FR 9 · RL 4 · RR 13 cm |
| stesso terreno | Milenco, 2 cunei | FR 4 · RR 13 cm |
| beccheggio 4° (P = 23 cm) | gradino 2,5 / max 10 | RL e RR **23,1 cm «oltre il cuneo»** |
| beccheggio 0,5°, rollio −0,4° | qualunque | **in piano**, nessun cuneo |
| beccheggio 1,2°, rollio 1,0° (V1.1) | Fiamma Level Up Jumbo (6·11), 3 cunei | FR **6** · RL **11** · RR **11** cm: con due soli cunei il rollio resterebbe corto di 0,47 cm (conta doppio); restano 0,32 tolleranze |
| stesso terreno (V1.1) | Fiamma Level Up Premium (7·13·17) | RR **13** · RL **7** cm; restano 0,89 tolleranze: dentro, ma vicino al limite (§10, n. 16) |
| beccheggio 3° (P = 17,3 cm) (V1.1) | Premium | RL e RR **17 cm** (3° gradino; restano 0,08 tolleranze) |
| stesso terreno (V1.1) | Jumbo | RL e RR **17,3 cm «oltre il cuneo»** (max 11) |

### 3.9 Neon: rosso, arancione o spento (V1.2)

Sta nel blocco `CORE`, accanto al calcolo dei consigli e **senza toccarlo**. Si guarda `neonNeed(res)` = il più grande `raw` fra le quattro ruote, cioè l'altezza che serve sotto la ruota più bassa (`R + P`, §3.3, in cm), e `wedgeTop(cfg)` = il gradino più alto
del modello di cunei scelto (con cunei a mano, l'altezza massima).

```
neonKind(res, level, cfg, prev):
    se level                                    → null      spento: camper in tolleranza (con l'isteresi del verde, §8)
    reach = wedgeTop(cfg) + NEON_MARGIN         NEON_MARGIN = 15 cm
    se neonNeed(res) > reach − (prev === 'red' ? NEON_HYST : 0)    NEON_HYST = 2 cm
                                                → 'red'     non è possibile mettere in piano (rosso, lento)
    altrimenti                                  → 'orange'  si può migliorare con i cunei (arancione, molto lento)
```

* **Rosso** = serve più del gradino più alto **più 15 cm**. L'app dice «Non è possibile mettere in piano» e **non** indica né ruote né centimetri (richiesta dell'utente, 2026-12-05). **Arancione** = l'app si comporta come prima: «Solleva N ruote», centimetri e gradino.
* **Fascia arancione estesa:** fra il gradino più alto e il gradino più alto + 15 cm il consiglio dice «oltre il cuneo (max X cm)» (V1.0) ma il neon è arancione e le ruote si mostrano. È la conseguenza dell'interpretazione di «aggiungiamo alla misura 15 cm di tolleranza» (§10, n. 19; §11, n. 19).
* **Isteresi:** per tornare da rosso ad arancione bisogna scendere di 2 cm sotto la soglia (`prev` è l'ultimo stato deciso, `neonNow`). Con il camper in movimento le misure ballano: senza isteresi il banner passerebbe da «Non è possibile» a «Solleva 2 ruote» a ogni lettura.
* Il confine è lo stesso per ogni modello di cunei (la soglia segue `wedgeTop`) e **non dipende** da `computeLifts`: il test `test-neon.mjs` lo verifica su ±9° a passi di 0,25° con quattro modelli, e controlla che con il rosso nessuna combinazione di cunei «stia» (`res.fit` è nullo).

Esempi (passo 330, carreggiata 170, tolleranza 0,6°, 3 cunei; calcolati con il codice):

| Terreno | Cunei | Serve sotto la ruota più bassa | Soglia rosso | Neon |
|---|---|---|---|---|
| beccheggio 0,3°, rollio 0,2° | qualunque | – | – | **spento** (in piano) |
| beccheggio 1,2° | manuali 2,5 / max 10 | 6,9 cm | 25 | arancione: RL e RR 7,5 cm |
| beccheggio 4° | manuali 2,5 / max 10 | 23,0 cm | 25 | arancione: «oltre il cuneo» |
| beccheggio 5° | manuali 2,5 / max 10 | 28,8 cm | 25 | **rosso** |
| beccheggio 3°, rollio 3° | manuali 2,5 / max 10 | 26,2 cm | 25 | **rosso** |
| beccheggio 5° | Jumbo (6 · 11) | 28,8 cm | 26 | **rosso** |
| beccheggio 5° | Premium (7 · 13 · 17) | 28,8 cm | 32 | arancione |
| beccheggio 6° | Premium | 34,5 cm | 32 | **rosso** |

---

## 4. I quattro punti di appoggio e i cunei

* **Quattro angoli** `FL FR RL RR` (`WHEEL_KEYS` / `CORNERS`). Per ciascuno il risultato ha `raw`, `cm`, `steps`, `over`. A schermo si vedono solo le ruote con `cm > 0`,
  ordinate dalla più alta alla più bassa.
* **Chi riceve il cuneo più alto:** sempre la ruota **più bassa** del terreno (`c`). Le vicine ne ricevono uno uguale o più basso. La ruota diagonalmente opposta non si alza mai.
* **«Quanti cunei hai» (2 o 3).** È un limite al **numero di ruote consigliate**, non una modalità di calcolo diversa:
  con 2 cunei non si consigliano più di 2 ruote; con 3 e un **modello preimpostato** si provano anche le terne (utili con gradini molto distanziati, per esempio i
  Milenco 4·9·13·17,8); con cunei **manuali** e rampa il calcolo esatto usa al massimo 2 ruote, quindi 3 cunei danno gli stessi consigli di 2 (verificato nei test).
* **Un cuneo solo** è consigliato quando una sola ruota è troppo bassa e le altre sono alla stessa quota (caso `R ≈ P`, o buca sotto una ruota). Il banner dice «Basta un cuneo: …».
* **Modelli preimpostati** (`WEDGE_PRESETS`; altezze dei gradini in cm come le dichiarano costruttori e rivenditori; da confrontare con i cunei reali):

  | `id` | Nome | Gradini | Dal |
  |---|---|---|---|
  | `fiamma-level-up` | Fiamma Level Up | 4 · 7 · 10 | V1.0 |
  | `fiamma-level-up-jumbo` | Fiamma Level Up Jumbo | 6 · 11 (due soli gradini) | **V1.1** |
  | `fiamma-level-up-premium-s` | Fiamma Level Up Premium S | 4 · 8 · 12 | V1.0 |
  | `fiamma-level-up-premium` | Fiamma Level Up Premium | 7 · 13 · 17 | **V1.1** |
  | `thule-levelers` | Thule Levelers | 4,4 · 7,8 · 11,2 | V1.0 |
  | `milenco-quattro-3` | Milenco Quattro 3 | 4 · 9 · 13 · 17,8 | V1.0 |

  Un modello ha la precedenza su gradino e altezza massima. Id sconosciuto (anche `constructor`, `__proto__`) = nessun modello. L'ordine dell'elenco è quello del menu delle Impostazioni.
  **I «gradini» sono le altezze su cui poggia la ruota, non l'altezza totale del cuneo.** Nei disegni quotati di Fiamma la quota più alta comprende il fermo di fine corsa (circa 3 cm): Level Up 13 = 10 + 3, Jumbo 14 = 11 + 3, Premium 20 = 17 + 3.
  Per aggiungere un modello si dà il suo elenco di gradini veri (crescente, almeno due; il Jumbo ne ha due), non l'altezza totale (§10, n. 17; §13, n. 7).
  **Jumbo e Premium si vendono a coppia** (un kit = due cunei, con la borsa): chi ha un solo kit imposta «Cunei a disposizione» = 2; con 3 l'app può proporre tre cunei, cioè più di un kit.
* **Cunei manuali** (`preset: 'custom'`): gradino `g` e altezza massima `H` → gradini `g, 2g, …` fino a `H` (calcolati senza errori di virgola). **Gradino 0 = rampa continua**
  (altezza esatta al millimetro, fino a `H`). Un gradino più alto di `H` non lascia nessun gradino: tutto è «oltre».
* **«Oltre il cuneo»** (`over`): serve più del gradino più alto. L'app mostra l'altezza esatta per eccesso e dice «oltre il cuneo (max X cm)»; avvisa anche
  «Pendenza forte, oltre 12°» e «Serve più di X cm: cerca un punto meno inclinato o usa due cunei sovrapposti».
* **Ruota «più alta»** (dosso): si consiglia di alzare la ruota opposta in diagonale, con un cuneo solo (il modello è simmetrico).
* **Rilettura dopo ogni passo.** Mettere i cunei uno alla volta e rileggere converge in pochi passi (test: al massimo 5 letture; tutti insieme: al massimo 3).

---

## 5. Calibrazione e compensazione dell'inclinazione del telefono

**Perché serve.** Il telefono non sta mai perfettamente parallelo al telaio: sul tavolo, sul letto o sul cruscotto ha un'inclinazione propria di qualche decimo di grado
(la simulazione usa 0,7° e 0,4°, `SIM_SURFACE`). Senza correzione quell'errore finirebbe tutto nel consiglio sui cunei.

**Il «piano».** È la posizione di «in piano» *vista dal telefono nel posto in cui lo si appoggia*. Si memorizza (`capturePlane`) **quando il camper è già in piano**, controllato
con una livella a bolla vera: l'app si fida di questa premessa. Procedura e criteri:

1. Deve già arrivare un dato recente dai sensori (non più vecchio di `maxAgeFor`).
2. Conto alla rovescia di **3 s** («Lascia fermo il telefono»), poi **2 s** di misura con barra di avanzamento.
3. Sulla finestra di 1,9 s si controllano: abbastanza campioni (`clamp(round(frequenza·1,9·0,6), 5, 20)`), dato fresco, **dispersione ≤ 0,35°**, **accelerazione lineare ≤ 0,25 m/s²**
   (se disponibile), e che, nel riferimento del camper, `uz ≥ 0,9` (telefono quasi in piano, schermo in su). Se la sorgente cambia durante la misura, si annulla.
4. Si salva `{ id, name (≤30), orient, ref, savedAt, sim, src, dev }` dove **`ref` = direzione media «su» nel riferimento del camper** (già mappata con l'orientamento
   scelto) e `src`/`dev` dicono con quale sensore è stata presa (`sim: true` = presa in simulazione, mostrata come «(prova)»).

**Compensazione** (`alignToZ`, `chassisUp`). A ogni misura:

```
u = normalizza( alignToZ(ref) · deviceToVehicle(g, montaggio) )
```

`alignToZ(ref)` è la **rotazione minima** (Rodrigues, asse `(refy, −refx, 0)/|…|`, angolo `acos(refz)`) che porta `ref` su Z, **senza alcuna rotazione attorno alla verticale
(nessuna imbardata)**. Quindi: nella posizione memorizzata `u = (0,0,1)` → beccheggio e rollio zero; ogni scostamento da lì è inclinazione del camper. Senza piano (`Nessuno (superficie in piano)`)
non c'è correzione: si assume che il telefono sia parallelo al telaio.

Conseguenze da conoscere:
* **Il telefono va appoggiato rivolto verso una delle quattro direzioni consentite** (cabina/destra/retro/sinistra) e **nello stesso modo** in cui è stato memorizzato il piano:
  la correzione ignora l'imbardata, quindi un telefono ruotato di un angolo qualunque rispetto agli assi mescola un po' beccheggio e rollio (errore ≈ inclinazione × seno dell'angolo di rotazione).
* Si possono salvare **più piani** (tavolo, letto, cruscotto) e scegliere quello attivo (`planeSel`, «Usa»). Ogni piano ricorda con quale sorgente è stato preso; se si cambia
  sorgente, l'app avvisa («Il piano … è stato memorizzato con il telefono e ora usi un sensore esterno: la misura può avere uno scarto»).
* **L'orientamento memorizzato nel piano (`orient`) serve solo a mostrarlo nell'elenco**: il calcolo usa l'orientamento impostato *adesso* e l'app **non avvisa** se è diverso da quello del piano attivo (§10, n. 8).
* Per i sensori esterni, dopo aver cambiato il montaggio degli assi bisogna **memorizzare di nuovo** i piani (lo dice la guida nell'app).

---

## 6. Gestione dei sensori (telefono e IMU esterni)

**Che cosa si usa davvero.** Solo la **direzione della gravità** misurata dall'accelerometro, a camper fermo. Nessuna fusione con giroscopio o magnetometro, nessuna integrazione nel
tempo: l'app è un inclinometro statico. (Anche un «IMU» completo come il WitMotion WT9011DCL viene usato solo per l'accelerazione.)

**Ingresso unico: `pushSample(a, t, lin, src)`.** Riceve `a` in m/s² (con la gravità) nel riferimento del sensore, l'istante `t` e (solo dal telefono) `lin`, la norma dell'accelerazione
senza gravità. **Scarta** le misure con modulo fuori da 4–16 m/s² (dati assurdi), **normalizza**, conserva `{t, g, mag, lin}` in `buf` per 3,5 s. Da qui in poi l'app non sa da dove vengano.

**Telefono (`onMotion`, `onOrientation`).**
* Fonte principale: `devicemotion` → `accelerationIncludingGravity` (e `acceleration` per `lin`).
* Riserva: `deviceorientation` (`beta`, `gamma`) trasformati in un vettore di gravità, **solo se** negli ultimi 1,5 s non sono arrivati dati da `devicemotion`.
* **iOS** invia il segno invertito: si moltiplica per −1 (`IOS`); l'interruttore «Inverti il segno dei sensori» (`invert`) lo fa a mano per telefoni che lo richiedono.
  Su iOS i permessi vanno chiesti con un tocco (`requestPermission`); su Chrome Android `requestPermission()` risponde solo «granted/denied» e viene chiamato all'avvio.
* Chrome espone i sensori **solo in contesto sicuro (https)** e non dentro anteprime/iframe: `noSignalInfo` spiega in italiano perché non arrivano dati (file locale, anteprima, permesso negato…).

**Sensori esterni.** Selezionati con «Sensore» (Telefono / Bluetooth / USB). Dichiarano l'orientamento di montaggio (asse X e asse Z, §3.2). Profili in §7. Se il sensore
non è collegato, o i dati sono vecchi, l'interfaccia **non mostra gli ultimi valori rimasti**: mostra «Sensore non collegato» / «Nessun dato» con la causa probabile.

**Controllo di posizione (`sensorNote`).** Telefono a schermo in giù (`uz < −0,9`) → suggerisce «Inverti il segno»; non in piano (`uz < 0,9`) → «Appoggia il telefono in piano»; per i sensori esterni
messaggi analoghi sugli assi X e Z.

**Simulazione.** «Usa valori simulati» genera misure con due cursori (beccheggio, rollio da −8° a +8°) più un rumore piccolo (circa ±0,0002 relativo e ±2 mm/s²), con l'orientamento corrente e una superficie
d'appoggio inclinata (`SIM_SURFACE`). Serve per provare l'app senza sensori e per i test nel browser. I piani presi in simulazione sono etichettati.

**Diagnostica** (Impostazioni › Diagnostica sensori): sorgente, campioni al secondo, contesto sicuro, indirizzo, permesso, vettore «su», angoli dei due assi grezzi, modulo, dispersione; per i sensori
esterni anche byte ricevuti, misure lette/accettate, ultimi byte in esadecimale e (profilo testo) l'ultimo testo.

---

## 7. Bluetooth (BLE) e USB (Web Serial)

**Requisiti:** Chrome (Android), pagina in **contesto sicuro (https)**, non dentro un'anteprima. `extSupport(kind)` controlla e dà il messaggio in italiano. La riga «Chrome 148 o più recente» per la porta USB su Android
**non è stata verificata** (§10, n. 3).

**Profili** (`PROFILES`):

| Profilo | Bluetooth | USB | Formato |
|---|---|---|---|
| `text` «Testo semplice (fai da te)» | Nordic UART: servizio `6e400001-b5a3-f393-e0a9-e50e24dcca9e`, notifiche `6e400003-…` | sì | una riga di testo per misura con almeno 3 numeri X, Y, Z, per esempio `0.012,-0.034,0.998` |
| `witmotion` «WitMotion WT901BLE / BWT901» | servizio `0000ffe5-0000-1000-8000-00805f9a34fb` (poi la forma corta `0xffe5`), notifiche `0000ffe4-…` (poi `0xffe4`) | sì | pacchetti binari WitMotion |
| `custom` «Bluetooth personalizzato» | UUID di servizio e caratteristica scritti dall'utente | **no** | intero a 16 bit o decimale a 32 bit, little/big endian, offset, divisore, unità |

**Parser** (blocco PARSERS; ognuno tiene da parte i byte incompleti fra una notifica e l'altra):
* **Testo** (`makeTextParser`): decodifica UTF-8 a flusso, divide per righe (`\n`, `\r`, `\r\n`), estrae i numeri con un'espressione regolare, salta `skip` colonne iniziali (0–10, per un orario, per esempio), usa i primi 3.
  Unità: `g`, `m/s²`, `mg` o **automatica**: dalle prime 8 righe prende la mediana del modulo (0,5–2 → g · 6–14 → m/s² · 500–2000 → mg; altrimenti chiede di scegliere). Una riga lunga più di 300 caratteri senza a capo viene scartata.
* **WitMotion** (`makeWitParser`): cerca l'intestazione `0x55`; pacchetti `0x55 0x61` (e `0x71`) di **20 byte** e pacchetti `0x55 0x5X` di **11 byte con somma di controllo**; usa solo l'accelerazione
  (`int16 little-endian · 16·9,80665/32768`, cioè **fondoscala ±16 g**, valore di fabbrica). Per i pacchetti da 11 byte la somma viene verificata; per quelli da 20 no.
* **Personalizzato** (`makeCustomParser`): `X, Y, Z` consecutivi da `offset` byte; valore = `lettura · unità / divisore`; notifica troppo corta → nota di errore.

**Bluetooth** (`bleConnect`, `bleOpen`, `bleRetry`, `bleStop`). `requestDevice({acceptAllDevices: true, optionalServices: …})` (l'utente sceglie dall'elenco), `gatt.connect()`,
ricerca di servizio e caratteristica provando i codici in ordine (si passa al successivo solo su `NotFoundError`), `startNotifications()`. Se il collegamento cade: stato «Connessione persa» e **riconnessione
automatica con attesa crescente** `min(1000·2ⁿ, 15000)` ms per **13 tentativi** (n = 0…12); poi «Non riesco a ricollegarmi… tocca Collega». Un contatore `ext.run` e il flag `ext.userStop` evitano che una
connessione vecchia interferisca con una nuova o con una disconnessione voluta. Gli errori sono tradotti in italiano (`bleErr`).

**USB** (`serialConnect`, `serialOpen`, `serialLoop`, `serialAuto`, `serialStop`). `requestPort()` poi `port.open({baudRate})` (velocità: 9600 … 921600, predefinita 115200); lettura continua con `reader.read()`
che alimenta lo stesso parser. Se è selezionata la sorgente USB e una porta è già stata concessa, **si apre da sola** all'avvio e al collegamento del cavo (`serialAuto`, evento `connect`).
Cavo staccato → «Cavo scollegato. Ricollegalo e tocca Collega» (nessuna riconnessione ciclica). Serve un cavo **OTG**.

**Stato mostrato** (`ext.status`): `idle` non collegato · `connecting` mi collego · `live` collegato (con le misure al secondo) · `lost` connessione persa · `error`.

**Stato di prova:** i tre profili sono provati solo con **dispositivi finti** (test Node sui parser, test Playwright con Bluetooth e porta seriale simulati). Il WitMotion è stato scritto dalla
documentazione del costruttore e **mai provato con un sensore vero** (§10, n. 2).

---

## 8. Rilevamento del movimento e stabilizzazione delle misure

* **Finestra di media** (`windowStats`, `winFor`): media della *direzione* dei campioni più recenti, su **800 ms** se arrivano ≥ 10 misure/s, **1200 ms** se ≥ 4, **2000 ms** altrimenti. Ne esce anche la
  **dispersione** (`spread`: scarto quadratico medio in gradi dei vettori rispetto alla media), l'accelerazione lineare massima (`lin`, solo dal telefono) e l'**età** dell'ultimo campione.
* **Dati vecchi:** se l'ultimo campione ha più di `maxAgeFor` (1,5 s con ≥ 10 misure/s, altrimenti 2,5 s) → «nessun dato»: non si mostrano valori stantii.
* **Movimento** (`renderCore`): `moving = spread > 0,5° || lin > 0,3 m/s²`. Quando è vero l'interfaccia si attenua (`is-moving`), compare «In movimento: attendi che il camper sia fermo» e il conteggio
  del raglio si azzera. I sensori esterni non hanno `lin`: per loro conta solo la dispersione.
* **Isteresi del verde:** si entra in «In piano» con entrambi gli assi ≤ tolleranza; **una volta in piano si resta nel verde fino a 1,25 × tolleranza**. Evita lo sfarfallio al confine.
* **Memoria del consiglio:** `lastLifts` torna a `computeLifts` come `prev` (§3.6): a parità di qualità si tiene lo stesso consiglio. Si azzera quando si è in piano o non ci sono dati.
* **Quantizzazione:** i consigli sono a gradini (o al millimetro), quindi il rumore piccolo non cambia i numeri; l'elenco dei cunei si ricostruisce solo se cambia la firma.
* **Memorizzazione del piano:** i criteri rigidi di §5 (dispersione ≤ 0,35°, lineare ≤ 0,25).
* **Raglio** (`makeBrayTimer`, blocco BRAY): `tick(enabled, level, still, now)` → il raglio è *dovuto* dopo **4 s (`BRAY_HOLD_MS`) di bolla verde e camper fermo**; dopo averlo suonato non si ripete finché non si
  è stati **fuori dal verde per 2 s** (`BRAY_REARM_MS`); se fra due controlli passa più di **1 s** (`BRAY_GAP_MS`: schermo spento, pagina in pausa) la costanza ricomincia. Senza dati il conteggio si azzera.
  L'audio (mp3 incorporato, `BRAY_GAIN = 2`, WebAudio) parte solo dopo un tocco dell'utente (regola di Chrome): se serve, l'app lo dice.
* **Bip e vibrazione** (`alertsTick`, se attivi): bip a 660 Hz sempre più frequenti avvicinandosi (intervallo `clamp(220 + (err − tol)·420, 220, 1600)` ms); al raggiungimento del piano due note (880 e 1175 Hz) e vibrazione `[120,80,120]`.
* **Neon** (`neonUpdate`, V1.2): la decisione di adesso (`neonNow`, con l'isteresi di 2 cm di §3.9) guida subito testi, ruote ed elenco; la **luce** la segue con un ritardo: si accende dopo che il nuovo stato dura da **0,3 s**, cambia colore dopo **0,6 s**, si spegne **subito**
  (dissolvenza di 0,6 s dall'opacità di quel momento). Così, con il camper in movimento e le misure che ballano, il neon non riparte a ogni lettura. Senza dati il neon si spegne.
* **Frequenza di disegno:** ≈ 11 Hz (al massimo ogni 90 ms).

---

## 9. Funzioni già implementate

**Misura e consiglio**
- [x] Beccheggio e rollio in gradi e in percentuale, con testo («muso più alto», «sinistra più alta»), bolla con anello di tolleranza
- [x] Consiglio per ruota con centimetri e numero di gradino; «Solleva N ruote», «Basta un cuneo», «In piano», «oltre il cuneo»
- [x] Modello a sospensione cedevole, soluzione esatta e ricerca fra i gradini veri; arrotondamento per eccesso; memoria del consiglio
- [x] 6 modelli di cunei preimpostati (4 dalla V1.0 + Jumbo e Premium dalla V1.1) + cunei manuali (gradino e altezza massima) + rampa continua; **2 o 3 cunei**
- [x] Tolleranza regolabile 0,2–2° (cursore a passi di 0,1°), **predefinita 0,7° dalla V1.3** (0,6° prima) e **da confermare con «Salva» / «Non salvare»** (V1.3); isteresi del verde
- [x] Rilevamento del movimento; avvisi di contesto (sensore fuori posizione, pendenza forte, piano preso con un altro sensore)

**Piani e dati**
- [x] Più piani salvati, scelta del piano attivo, memorizzazione guidata con conto alla rovescia e controlli, rinomina, eliminazione con doppio tocco
- [x] Salvataggio nel telefono (`localStorage`) con avviso se non disponibile; copia di sicurezza e ripristino per copia/incolla di testo
- [x] Ripristino delle impostazioni predefinite (doppio tocco)

**Sensori**
- [x] Sensori del telefono (movimento e orientamento) con orientamento selezionabile in 4 direzioni, correzione per iOS e inversione manuale
- [x] Sensore esterno **Bluetooth** (testo/Nordic UART, WitMotion, personalizzato) e **USB** (testo, WitMotion), con montaggio degli assi, riconnessione automatica, diagnostica
- [x] Simulazione con cursori; diagnostica dei sensori

**Interfaccia**
- [x] Tre schede (Livella, Piani, Impostazioni); tema chiaro/scuro automatico; testi in **italiano o inglese** a scelta (V1.2)
- [x] **Vista orizzontale a schermo fisso**: palco 960 px di larghezza e 352–500 di altezza scalato sullo schermo, schermo intero e blocco dell'orientamento (se il browser li concede), margini di sicurezza,
  testi rimpiccioliti a tre livelli (`c1`–`c3`) se il contenuto non sta, invito a ruotare il telefono se è in verticale. Pensata per il monitor del camper in cast
- [x] Schermo sempre acceso (Wake Lock), bip e vibrazione, raglio dell'asinello (con pulsante di prova)
- [x] **Neon rosso/arancione** dietro il camper (V1.2): rosso lento se non è possibile metterlo in piano con i cunei scelti (+ 15 cm), arancione molto lento se si può migliorare, spento in piano; «riduci movimento» rispettato (§3.9, §8)
- [x] **«Non è possibile mettere in piano»** (V1.2): con il neon rosso il banner lo dice e non indica né ruote né centimetri; con l'arancione tutto come prima
- [x] **Icona per lo schermo intero in orizzontale** dalla vista verticale (V1.2): stessa funzione di Impostazioni › *Orizzontale fisso*
- [x] **Domanda «Da che parte ruoti il telefono?»** (V1.3) prima della vista orizzontale con un tocco (icona o *Orizzontale fisso*), con il telefono come sensore: A sinistra / A destra / Annulla; imposta «Parte alta del telefono verso»
- [x] **Ritorno in verticale verso la cabina** (V1.3): passando da orizzontale a verticale «Parte alta del telefono verso» torna sempre su Cabina (solo con il telefono come sensore)
- [x] **Finestra delle domande** riutilizzabile (V1.3): modale, accessibile da tastiera e dai lettori di schermo, in italiano e in inglese, chiara e scura
- [x] **Scelta della lingua** in Impostazioni (V1.2): italiano (predefinito) o inglese, tutta l'app tradotta, numeri e date secondo la lingua, scelta che resta alla riapertura e non cambia con «Ripristina» o con la copia di sicurezza
- [x] **Pulsante di condivisione** (V1.3.1 «Ti piace Ciuchino? Dillo ad un amico!»; dalla V1.3.2 è il pulsante di destra, «Dillo ad un amico!», nella riga delle due scelte): manda il link dell'app (`SHARE_URL`) con il menu «Condividi» del telefono; senza il menu copia il link («Link copiato.»); se nemmeno la copia funziona, lo scrive a schermo. Non cambia e non salva niente
- [x] **«Ti piace Ciuchino Level?» con due scelte** (V1.3.2) in fondo a Impostazioni, sopra la riga della versione: un tocco apre (un altro richiude) una riga con, **a sinistra, «Dona con PayPal»** (collegamento che apre in un'altra scheda la pagina di donazione PayPal dell'utente, `#donateBtn`) e, **a destra, «Dillo ad un amico!»**. Le scelte partono chiuse, restano aperte finché non si tocca di nuovo il pulsante e non si salvano; aprendo, la pagina scorre il minimo necessario perché la riga si veda sopra la barra delle schede
- [x] **Link nuovo di «Dona con PayPal»** (V1.3.3): il titolo della donazione è «Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!» (cinque lingue; «beacoup» è scritto come nel link dato); il link sta nell'HTML (`#donateBtn`); **non è stato provato dall'assistente** (§10, n. 33)
- [x] **Popup dell'asino su iPhone e iPad** (V1.3.3): all'avvio, se il telefono è un iPhone, un iPod o un iPad (anche l'iPad che si presenta come un Mac), compare a tutto schermo l'asino con gli occhiali da sole; l'app resta visibile sotto, scurita e ferma (`inert`), il popup non si chiude e toccando l'asino si sente il raglio. Android e computer non lo vedono mai (con `#iphone` in fondo all'indirizzo sì: anteprima). Provato solo con un Chromium che si finge iPhone e iPad (§10, n. 32)
- [x] **Il nome «Donkey Level»** (V1.4): in italiano, dentro l'app, si legge «Ciuchino Level» (intestazione, piè di pagina, pulsante «Ti piace…?», titolo del menu «Condividi»); in inglese «Donkey Level»; titolo della pagina e nome dell'app installata «Donkey Level». Cambiano solo i nomi: nessuna funzione (§10, n. 38)

**Installazione**
- [x] PWA installabile da Chrome (manifest, icone «any» e «maskable», service worker con uso senza rete), funziona anche in una sottocartella
- [x] Pannello «Installa come app» che controlla manifest, icone, service worker e modalità di visualizzazione e dice cosa non va; pulsante «Installa l'app»

---

## 10. Problemi conosciuti e aspetti ancora da verificare

> Nessuno di questi punti è stato corretto nella V1.0, nella V1.1, nella V1.2 né nella V1.3, né nella V1.3.1, né nella V1.3.2 né nella V1.3.3 né nella V1.4: sono **documentati**, come richiesto. Sono in ordine di importanza pratica (i punti 16 e 17 sono nuovi della V1.1, i punti da 18 a 21 della V1.2, i punti da 22 a 25 della V1.3, i punti da 26 a 28 della V1.3.1, i punti da 29 a 31 della V1.3.2, i punti da 32 a 35 della V1.3.3, i punti 36 e 37 della chiusura stabile, il punto 38 della V1.4).

1. **Mai provata sul camper con inclinazioni reali.** Tutti i test della V1.0 e della V1.1 sono su Chrome del computer, con sensori simulati e dispositivi finti. L'utente ha usato le prime versioni sul Pixel 9 Pro XL
   (sensori del telefono, installazione come app) e le ha giudicate buone; le modifiche delle build 6 e 7 (modelli di cunei, 2 o 3 cunei, un cuneo solo, arrotondamento) i due modelli della V1.1, le tre novità della V1.2 (neon, icona, inglese), le due della V1.3 (domanda sul lato di rotazione, conferma della tolleranza), il pulsante «Condividi» della V1.3.1, le due scelte della V1.3.2 («Dona con PayPal» e «Dillo ad un amico!») e il popup dell'asino della V1.3.3 sono provati **solo con test e simulazioni**.
   Resta da fare una prova vera (§10.1 più sotto).
2. **WitMotion WT9011DCL (e famiglia):** il parser deriva dalla documentazione del costruttore, **non è mai stato provato con un sensore vero**. Il nome del profilo dice «WT901BLE / BWT901»; il modello che l'utente ha scelto per la prova è il WT9011DCL:
   UUID, formato dei pacchetti e frequenza vanno confermati con il sensore in mano. Se non funziona, la diagnostica mostra i byte ricevuti e il profilo «Bluetooth personalizzato» è la via di riserva.
   Il fondoscala ±16 g è una **ipotesi** (valore di fabbrica): se il sensore è configurato diversamente il modulo non torna e le misure vengono scartate (lo dice il messaggio «modulo … invece di circa 9,8»).
3. **USB su Android:** il messaggio dice che serve «Chrome 148 o più recente» per Web Serial. È un'**affermazione non verificata**; la porta USB non è mai stata provata su un telefono vero.
4. **iPhone/Safari non supportati e non provati.** Safari non ha Web Bluetooth né Web Serial; il codice per i permessi di movimento e l'inversione del segno su iOS c'è ma non è mai stato eseguito su un iPhone. **Dalla V1.3.3** su iPhone e iPad l'app non si usa: compare il popup dell'asino (n. 32) e quel codice resta nel file, ma da lì non ci si arriva.
5. **Il modello fisico è un'ipotesi.** Assume molle uguali sulle quattro ruote, baricentro al centro, assetto = piano ai minimi quadrati. Un camper vero può avere sospensioni anteriori e posteriori molto diverse
   (anche ±30% o più) e il rapporto reale «un cuneo inclina di h/2» può essere un po' diverso. L'app **rilegge** dopo ogni cuneo, ma i primi consigli potrebbero risultare un po' lunghi o corti. Da misurare con una prova.
6. **Arrotondamento «per eccesso» = compromesso, non assoluto** (§3.7). Su terreni casuali simulati (`node tools/study-advice.mjs`, V1.1; 2 e 3 cunei, seme fisso uguale per ogni riga):

   | Configurazione | Casi | Fuori tolleranza | «Corto» (> 10% della tolleranza) | Inclinazione media che resta |
   |---|---|---|---|---|
   | manuale 2,5/10, tol. 0,6° | 1470 | 0,0% | 26,1% | 0,38 tolleranze |
   | manuale 3/9, tol. 0,4° | 1697 | 2,3% | 37,9% | 0,51 |
   | manuale 5/15, tol. 0,5° | 1731 | 1,8% | 38,3% | 0,59 |
   | rampa continua 12, tol. 0,5° | 1534 | 0,0% | 0,0% | 0,06 |
   | Fiamma Level Up | 1470 | 0,0% | 33,9% | 0,42 |
   | Fiamma Level Up Jumbo (V1.1) | 1485 | 1,3% | 35,9% | 0,57 |
   | Fiamma Level Up Premium S | 1527 | 0,9% | 36,4% | 0,45 |
   | Fiamma Level Up Premium (V1.1) | 1577 | 2,2% | 33,7% | 0,66 |
   | Thule Levelers | 1509 | 0,0% | 32,3% | 0,44 |
   | Milenco Quattro 3 | 1579 | 1,9% | 31,5% | 0,48 |

   **Con la tolleranza predefinita della V1.3, 0,7°** (stesso strumento, righe «tol 0,7» aggiunte nella V1.3; stesso seme, stessi tipi di terreno; cunei 2,5/10 per tutti i modelli):

   | Configurazione | Casi | Fuori tolleranza | «Corto» (> 10% della tolleranza) | Inclinazione media che resta |
   |---|---|---|---|---|
   | manuale 2,5/10, tol. 0,7° | 1346 | 0,0% | 24,9% | 0,36 tolleranze |
   | Fiamma Level Up | 1346 | 0,0% | 31,0% | 0,41 |
   | Fiamma Level Up Jumbo | 1365 | 1,2% | 35,4% | 0,50 |
   | Fiamma Level Up Premium S | 1398 | 0,0% | 37,3% | 0,43 |
   | Fiamma Level Up Premium | 1434 | 0,8% | 29,6% | 0,56 |
   | Thule Levelers | 1377 | 0,0% | 31,8% | 0,41 |
   | Milenco Quattro 3 | 1437 | 1,2% | 32,6% | 0,44 |

   Con 0,7° i terreni già in piano (o oltre i cunei) sono di più e non si giudicano, quindi i «casi» sono meno. Rispetto a 0,6° la quota «fuori tolleranza» e l'inclinazione media che resta migliorano o restano uguali per tutti i modelli; solo il «corto» sale di poco, per il Premium S (da 36,4% a 37,3%) e per il Milenco (da 31,5% a 32,6%).
   Sono altri conteggi sugli stessi terreni casuali, **non** un cambio del calcolo.

   Le percentuali dei modelli già presenti nella V1.0 sono un poco diverse da quelle scritte allora (per esempio, «corto» del Fiamma Level Up: 34,2% → 33,9%; «fuori tolleranza» del Milenco: 2,3% → 1,9%): nella V1.0 il generatore casuale dello strumento era uno solo per tutte le righe,
   e aggiungere un modello spostava i terreni dei successivi; ora ogni riga riparte dallo stesso seme. Sono altri terreni casuali, **non** un cambio del calcolo (il blocco `CORE` è identico a parte l'elenco dei modelli).
   Il «corto» resta dentro la tolleranza (e quando si rilegge il verde lo conferma), ma **l'interfaccia non lo segnala**: il dato `res.fit.short` è calcolato e non mostrato.
   Il «fuori tolleranza» dei modelli a gradini grandi (Jumbo, Premium) ha la causa spiegata al punto 16.
7. **Consigli quasi alla pari: esce uno o l'altro, e poi resta. Con la rampa continua i centimetri possono «ballare».**
   a. *Pareggi.* Quando due combinazioni valgono quasi lo stesso, quale appare dipende dal rumore delle **prime letture**, e la memoria del consiglio (soglia 0,15, §3.6) la tiene finché resta valida: la stessa inclinazione può
      dare consigli diversi in momenti diversi. Esempio misurato: con i cunei a mano 2,5/10, passo 330, carreggiata 170, beccheggio 1,2° e rollio 1,0°, senza memoria il consiglio è «RR 10 + RL 5» (punteggio 1,39), con la memoria di
      «RR 10 + RL 2,5» (punteggio 1,42) resta quest'ultimo; in 40 prove nel browser è uscito RL 5 nove volte su dieci e RL 2,5 una volta su dieci (con il rumore di una sola lettura, in Node, 27%).
      Tutti e due lasciano il camper in tolleranza (0,26 e 0,44 tolleranze) e tutti e due sono «un po' corti» nel senso di §10, n. 6. Non è un errore del calcolo: è l'effetto dell'isteresi voluta (§11, n. 7). La V1.0 **non** lo corregge.
   b. *Rampa continua (gradino 0).* La memoria del consiglio funziona con i gradini; con la rampa il valore cambia di 0,1 cm quando il rumore attraversa un confine
      (nello studio: 1737 cambi su 2400 letture con rumore ±0,03° per lettura, 1673 nella V1.0 con altri terreni casuali; nell'uso reale la media su 0,8 s lo riduce). Mai misurato sul campo. L'uso previsto è con i cunei a gradini.
8. **Il piano non avvisa se l'orientamento del telefono è cambiato.** `plane.orient` è solo descrittivo (§5): se si cambia l'orientamento in Impostazioni dopo aver memorizzato un piano, il calcolo usa il nuovo orientamento con il vecchio `ref`.
   L'app avvisa solo se cambia la *sorgente* (telefono ↔ esterno). Regola d'uso: ogni piano va usato con il telefono appoggiato nello stesso posto e con lo stesso orientamento.
9. **La precisione dipende dalla qualità del piano memorizzato:** se il camper non era davvero in piano (o la livella a bolla era storta) l'errore si porta dietro in ogni misura. Non c'è un controllo incrociato.
10. **Le altezze dei modelli** sono quelle dichiarate da costruttori e rivenditori: i cunei reali possono differire di qualche millimetro. Nessuna è stata misurata. Per i due modelli della V1.1 vedi anche il punto 17.
11. **Etichette di versione:** nella V1.0 piè di pagina e cache dicevano «7», non «1.0»; dalla V1.1 dicono «versione 1.1» e `camper-in-piano-v1.1`, dalla V1.2 «versione 1.2» e `camper-in-piano-v1.2`, dalla V1.3 «versione 1.3» e `camper-in-piano-v1.3`, dalla V1.3.1 «versione 1.3.1» e `camper-in-piano-v1.3.1`, dalla V1.3.2 «versione 1.3.2» e `camper-in-piano-v1.3.2`, dalla V1.3.3 «versione 1.3.3» e `camper-in-piano-v1.3.3`. Vanno aggiornati insieme a ogni nuova versione (§13, n. 5); i test `pwa_test.py` e `ui_test_install.py` controllano i due nomi.
12. **Audio:** Chrome blocca i suoni finché l'utente non tocca lo schermo: il raglio e i bip possono partire solo dopo un tocco (l'app lo spiega). Il volume è quello multimediale. Non c'è un controllo del volume nell'app.
13. **Test nel browser:** richiedono Python, Playwright e Chrome (circa 18 minuti per l'intera serie). Usano un simulatore con un po' di rumore casuale e **non sono deterministici**: quattro controlli di `ui_test_v7.py` cadono su due punti di confine
    e per questo accettano più di un valore: «rampa continua, una ruota sola bassa» (confine di arrotondamento a 9,5 cm, rumore ±0,003 cm: accettati 9,3–9,7 cm) e i tre controlli dell'inclinazione 1,2°/1,0° con cunei a mano 2,5/10
    («Personalizzato», «3 cunei», «2 cunei»; pareggio fra RL 5,0 e RL 2,5, punto 7a: accettati tutti e due).
    Entrambe le tolleranze sono spiegate nei commenti del test. Se un'esecuzione futura mostra un'altra oscillazione dello stesso tipo, è molto probabile un altro pareggio e non un difetto, ma va controllato con `tools/study-advice.mjs`
    e con il modello fisico del test. I controlli sui due modelli della V1.1 (Jumbo, Premium) non cadono su confini: con 4000 letture rumorose simulate in Node il consiglio non cambia mai, e `ui_test_v7.py` è passato 5 volte di seguito (132/132).
    Gli URL di esempio usati dai test (`tiziano.github.io/camper`) non sono reali.
14. **File dell'utente:** il raglio (`src/assets/raglio_originale.mp3`) e l'immagine dell'icona (`src/assets/originali/donkey-level-originale.png`) sono forniti dall'utente: i diritti di uso e di redistribuzione sono suoi.
15. **Nessun controllo di precisione assoluta del sensore:** la qualità dell'accelerometro del telefono (offset, deriva con la temperatura) non è caratterizzata. Il piano memorizzato ne compensa la parte costante.
16. **Tolleranza troppo stretta per il primo gradino del modello: i cunei possono «rimbalzare» senza arrivare mai in piano** (emerso con i modelli della V1.1; vale per ogni modello).
    Un cuneo alto *h* sotto una sola ruota inclina il camper di *h*/2 su entrambi gli assi (§3.4): il primo gradino non può correggere meno di metà della sua altezza, cioè 3,5 cm di beccheggio per il Premium (primo gradino 7 cm).
    La tolleranza del beccheggio in centimetri è passo × sin(tolleranza): 3,456 cm a 0,6° con passo 330. Poiché 3,5 > 3,456, per qualche terreno **nessuna** combinazione di gradini lascia il camper entro la tolleranza: il consiglio migliore
    lascia il beccheggio a ±3,5 cm (±0,608°, cioè 1,01 tolleranze); la memoria del consiglio non si applica (vale solo entro la tolleranza, §3.6); e dopo aver messo i cunei l'app può proporre di spostarli da davanti a dietro e viceversa, senza mai diventare verde.
    Misurato con la prova a ciclo chiuso di `tests/test-core.mjs` (passo 330, carreggiata 170, 2 e 3 cunei, cunei messi tutti insieme o uno alla volta, terreni casuali con seme fisso). Percentuale di terreni che **non arrivano mai in piano**:

    | Modello (primo gradino, cm) | 0,3° | 0,4° | 0,5° | 0,6° (predefinita fino alla V1.2) | **0,7° (predefinita dalla V1.3)** |
    |---|---|---|---|---|---|
    | Fiamma Level Up (4) | 15,4% | 0% | 0% | 0% | 0% |
    | Fiamma Level Up Jumbo (6) | 69,9% | 41,3% | 4,5% | **0%** | 0% |
    | Fiamma Level Up Premium S (4) | 24,9% | 0% | 0% | 0% | 0% |
    | Fiamma Level Up Premium (7) | 80,1% | 62,1% | 33,1% | **1,4%** (22 su 1605) | 0% |
    | Thule Levelers (4,4) | 28,7% | 0% | 0% | 0% | 0% |
    | Milenco Quattro 3 (4) | 21,4% | 0% | 0% | 0% | 0% |

    Il Premium arriva a 0 già da 0,61° (0,62° e 0,65° nei test); il cursore delle Impostazioni va a passi di 0,1°, quindi il primo valore utile è **0,7°**. Il limite c'era già nella V1.0 per tolleranze molto strette (a 0,3° con i quattro modelli di allora)
    ma non era stato misurato né scritto. Con la V1.1 e la V1.2 (predefinita 0,6°) toccava la tolleranza **predefinita** solo il Premium. **Dalla V1.3 il predefinito è 0,7° e il limite non tocca più nessuno dei sei modelli** (ultima colonna: 0% ovunque); ricompare se si sceglie una tolleranza più stretta (Premium a 0,6° e sotto, Jumbo sotto 0,6°). I cunei manuali non sono stati misurati: vale la stessa regola.
    **Regola pratica:** metà del primo gradino deve stare dentro passo × sin(tolleranza). *Rimedi per l'utente:* con il Premium tolleranza 0,7° o più; con il Jumbo non scendere sotto 0,6°; altrimenti «Personalizzato» con un gradino più piccolo.
    La V1.1 **non** corregge e **non** avvisa: l'algoritmo non è stato toccato (la richiesta era aggiungere modelli). Miglioria possibile, non fatta: avviso nelle Impostazioni quando metà del primo gradino supera passo × sin(tolleranza).
    Dove sta la prova: l'ultimo controllo della sezione 17 di `test-core.mjs` (limite del Premium a 0,6° e suo superamento a 0,7°; Jumbo a 0,6° e 0,5°); le prove fisiche del Premium usano 0,7° (`testTol`).
17. **Altezze dei due modelli della V1.1: lette da disegni e schede, non misurate.** Fonti consultate il 2026-12-03/04: la schermata dell'inserzione Amazon.it del Fiamma 97901-053 Kit Level Up Jumbo fornita dall'utente (disegno quotato 14 / 11 / 6 cm, 58 × 24 cm, e miniature con
    Level Up 13 / 10 / 7 / 4 cm, 57 × 20 cm, e cuneo grande 83 × 26–31 cm, quote 20 / 17 / 13 / 7 cm); la scheda di Camperlands per il Jumbo (580 × 240 × 140 mm, «due livelli, 6 e 11 cm», venduto in coppia con la borsa) e quella di Berger Camping UK per il Premium
    (articolo 111559: «83 × 31 × 20 cm», 3 livelli «7, 13, 17 cm», 5 t per asse, set di 2 cunei, codice Fiamma 97901-058).
    a. *Altezza totale e gradini.* La quota più alta dei disegni è l'altezza totale, con il fermo di fine corsa (circa 3 cm): 13 = 10 + 3, 14 = 11 + 3, 20 = 17 + 3. La ruota poggia sui gradini, quindi nell'app sono 6 · 11 e 7 · 13 · 17; 14 e 20 **non** sono gradini.
    b. *Fonti discordanti sul Jumbo.* Un rivenditore (Jackson's) elencava tre livelli 4 · 7 · 10 (quelli del Level Up standard: probabile scheda copiata); il disegno dell'utente, Camperlands, Thomas Touring e mhw-bike indicano due livelli, 6 · 11: si è seguito il disegno.
    c. *Il nome «Premium».* Il cuneo grande della miniatura non era etichettato; la scheda di Berger Camping lo identifica come Fiamma Level Up Premium (stesse quote: 83 cm, 20 cm, gradini 7 · 13 · 17). Se i cunei reali risultassero diversi, si sceglie «Personalizzato» o si corregge la riga in `WEDGE_PRESETS`.

18. **Neon, icona e inglese provati solo su un computer** (V1.2). Chromium con sensori simulati: non su un telefono, non sul monitor in cast, non sul camper. Non sono misurati: il consumo di batteria con il neon acceso a lungo, la fluidità sul Pixel 9 Pro XL,
    l'aspetto della luce al sole o su uno schermo diverso, né la lettura da lontano del banner rosso. L'animazione cambia solo l'opacità di un livello a parte, quindi dovrebbe costare poco, ma «dovrebbe» non è «misurato».
19. **Le soglie del neon sono interpretazioni** della richiesta (2026-12-05) fatte dall'assistente che ha scritto la V1.2, senza una risposta dell'utente alle domande poste prima di cominciare: «15 cm di tolleranza» = 15 cm **oltre il gradino più alto**; isteresi 2 cm; la luce si accende dopo 0,3 s e cambia colore dopo 0,6 s;
    il neon è attivo **anche da fermo** (la richiesta diceva «quando il camper è in movimento»); in tolleranza **si spegne** (nessun neon verde); la fascia fra «oltre il cuneo» e il rosso resta arancione. Si cambiano con una costante (`NEON_MARGIN`, `NEON_HYST` nel blocco `CORE`,
    i ritardi in `neonUpdate`) più i test che le nominano (`test-neon.mjs`, `ui_test_neon.py`). Non c'è un'impostazione per spegnere il neon (non richiesta). Vanno confermate con l'uso.
20. **L'inglese è stato scritto dall'assistente e non è stato riletto da una persona di madrelingua** (V1.2; V1.3: sette voci in più, 371 in tutto; V1.3.1: tre voci in più, 374 in tutto; V1.3.2: tre voci nuove al posto di una, 376 in tutto; V1.3.3: una voce in più, 377 in tutto; V1.4: una voce in più, 378 in tutto). 364 voci nella V1.2; scelte di vocabolario: «wedges» per i cunei, «step» per il gradino, «reference» per il piano memorizzato, «Level / References / Settings» per le schede, «Front / Right / Rear / Left» per le direzioni del telefono.
    Il test `test-i18n.mjs` garantisce che ogni testo abbia la sua traduzione, che i segnaposto coincidano e che non resti italiano, **non** che l'inglese sia elegante. Un messaggio nuovo scritto in un blocco puro (`PARSERS`, `BRAY`, `PWA`) o in un testo di errore va aggiunto al dizionario (§13, n. 8).
21. **Con il rosso l'app non dà alcun consiglio** (richiesta dell'utente). Se per un camper reale la soglia di 15 cm fosse troppo bassa (o troppo alta), l'utente vedrebbe «Non è possibile» anche quando qualche cuneo sarebbe servito (o, al contrario, il consiglio «oltre il cuneo» per ruote che non arrivano). Bolla, beccheggio e rollio restano sempre visibili.
    L'avviso «Pendenza forte, oltre 12°» di `renderCore` ora quasi non compare più (a 12° con le impostazioni predefinite servirebbero ~68 cm, e il rosso scatta oltre 25); resta raggiungibile con passo e carreggiata molto piccoli e cunei molto alti.
22. **Le due domande della V1.3 sono provate solo su un computer.** Chromium con schermo intero e blocco della rotazione **simulati** (`window.__fs`, `window.__lock`), tocchi veri con il protocollo di Chrome per il trascinamento, ma **mai sul Pixel 9 Pro XL** né su un monitor in cast. Non verificati: come Chrome per Android concede o rifiuta lo schermo intero e il blocco dopo il tocco sulla finestra
    (la richiesta parte dal clic su «A sinistra»/«A destra», che è un tocco vero, quindi dovrebbe andare come prima, ma «dovrebbe» non è «provato»); come si comporta il tasto «indietro» di Android con la domanda aperta (la finestra non ha una voce nella cronologia: fa quello che fa sempre, cioè esce dall'app o torna indietro); la comodità dei pulsanti con un dito vero su un telefono vero.
    Un difetto trovato e corretto con le prove: trascinando il dito sulla finestra scorreva la pagina sotto (154 px nella prova); ora no (`overscroll-behavior: contain`).
23. **L'app si fida della risposta «A sinistra / A destra».** Imposta «Parte alta del telefono verso» come detto e non controlla da che parte il telefono è davvero girato; il blocco della rotazione resta generico («orizzontale», qualunque dei due lati). Se si risponde «A destra» e poi si gira il telefono a sinistra, beccheggio e rollio risultano capovolti e l'app non se ne accorge
    (si vede nella bolla e con «Prova dei segni» in Diagnostica). Un controllo automatico (per esempio con `screen.orientation.angle`, o forzando `landscape-primary`/`landscape-secondary` secondo la risposta) non è stato fatto: non si può verificare senza un telefono vero e non era stato chiesto. Con il telefono appoggiato piatto, inoltre, il browser sceglie da solo il lato dell'orizzontale: la risposta dev'essere quella giusta.
24. **Le interpretazioni della V1.3** (l'utente non ha risposto alle domande di chiarimento; elenco completo nel CHANGELOG): «ruotato a destra/sinistra» = la parte alta del telefono punta a destra/sinistra del camper; la domanda solo con il telefono come sensore; Annulla/Esc/tocco fuori = nessun cambiamento; il ritorno a Cabina è assoluto (anche se prima era Retro) e riguarda solo il passaggio da orizzontale a verticale;
    la conferma della tolleranza scatta 0,35 s dopo l'ultimo spostamento, con «Non salvare» preselezionato; il nuovo predefinito 0,7° vale anche per chi aveva 0,6° salvato dalla V1.2 (una volta sola, tramite `dv`). Si cambiano con una costante o con poche righe (§13, n. 11–12).
25. **Piccoli limiti della finestra delle domande e del nuovo predefinito.** Il tocco fuori dalla finestra non conta per mezzo secondo dall'apertura (un utente molto veloce deve toccare due volte). Una seconda domanda che arriva con una già aperta vale «annulla» (nell'app oggi non può succedere: il resto è `inert`).
    Con 0,7° il verde è un po' più largo: «In piano» fino a 0,7° e, una volta in piano, si resta verdi fino a 1,25 × 0,7 = 0,875° (isteresi del §8): un rollio di 0,8° visto da «in piano» resta verde, mentre da 0,6° sarebbe diventato arancione (è la ragione per cui in `ui_test_v7.py` la buca da 5 cm parte da un punto lontano dal piano).
    Tornando a una versione precedente dell'app il campo `dv` si perde: uno 0,6° scelto a mano nella V1.3 diventerebbe 0,7° alla riapertura con la V1.3 (caso raro, non gestito). Lo studio statistico dei consigli (n. 6) è stato rifatto anche con 0,7° (righe «tol 0,7» di `tools/study-advice.mjs`; seconda tabella al n. 6).
26. **La V1.3.1 è una prova dell'aggiornamento, non del pulsante.** L'utente voleva vedere se un'app **già installata** sul suo Android si aggiorna da sola, senza codice di aggiornamento nuovo: «Non toccare null'altro nel codice, anche se pensi che potrebbe non funzionare… Così facciamo una prova». Il meccanismo è quello che c'era: service worker `sw.js` con «stale-while-revalidate» (serve subito la copia in memoria e intanto riscarica), `skipWaiting` e `clients.claim`, nome della cache cambiato a ogni versione.
    **Previsione** (dal codice e dalla documentazione di Chrome, dei service worker e di GitHub Pages; **non provata sul telefono**): dopo la pubblicazione GitHub Pages impiega fino a una decina di minuti, poi per fino a 10 minuti (`Cache-Control: max-age=600`, non modificabile) il browser può ancora ricevere i file vecchi; Chrome controlla `sw.js` a ogni apertura a freddo saltando la cache HTTP; **la prima apertura con rete dopo la pubblicazione mostra ancora la versione vecchia, quella successiva la 1.3.1**.
    Un'app mai chiusa (solo rimessa in primo piano) non controlla niente. Si riconosce dal piè di pagina («versione 1.3.1») e dal pulsante nuovo. Da annotare: ora della pubblicazione, ora di ogni apertura, se c'era rete, versione vista. Se dopo diverse aperture a freddo con rete e a oltre 20–30 minuti dalla pubblicazione si vede ancora la 1.3, il limite sta nel meccanismo (cache di GitHub Pages, WebAPK, memoria del browser) e non nel pulsante: serve un nuovo studio, non una correzione di questa versione.
    **Esito** (riferito dall'utente il 2026-12-05, alle 20:27, con le sue parole: «Si è aggiornata. Avevo l app installata sul telefono l ho dovuta chiudere. Non è un problema, ci sta che l'aggiornamento dei sistemi sia anche ritardato di diverso tempo, questo non mi interessa e va benissimo così»): **l'app installata si è aggiornata alla 1.3.1**, ma per vederlo l'utente ha dovuto **chiuderla** (e riaprirla): coincide con la previsione qui sopra (un'app mai chiusa non controlla niente). **Non sono stati misurati** né il tempo trascorso dalla pubblicazione né il numero di aperture, e all'utente non interessano: per questo la V1.3.2 non aggiunge alcun codice per accorciare l'attesa (§11, n. 28). È **una sola osservazione**, su un telefono (Pixel 9 Pro XL) e un'installazione: dice che il meccanismo esistente funziona, non quanto tempo ci mette né che funzioni sempre.
27. **Il pulsante «Condividi» è provato solo con un menu e degli appunti finti** (Chrome del computer: `navigator.share` e `navigator.clipboard` sostituiti nel test). Si è controllato che l'app chieda il menu con il link giusto, lettera per lettera, e che i ripieghi funzionino. **Non** si sa se WhatsApp o altre app ricevano il link, come lo mostri Android, né come si comporti il menu dentro l'app installata (WebAPK). Prova sul telefono: §10.1, n. 9. **Dalla V1.3.2** il pulsante è «Dillo ad un amico!», nella riga delle due scelte: il codice della condivisione è lo stesso e si prova allo stesso modo, aprendo prima «Ti piace Ciuchino Level?» (§10.1, n. 10).
28. **Piccoli limiti del pulsante** (V1.3.1). (a) Il messaggio del ripiego («Link copiato.» / «Copia questo link: …») **non si cancella cambiando lingua**: l'elenco dei messaggi azzerati in `applyLang` non è stato toccato (richiesta: non toccare altro); resta nella lingua di prima fino al tocco successivo. Compare solo senza menu «Condividi» o se Android lo rifiuta. (b) Il link è fisso nel codice (`SHARE_URL`): se il sito cambia indirizzo serve una nuova versione (§13, n. 13).
    (c) Si manda solo il titolo «Ciuchino Level» e il link, senza frase d'invito (non richiesta); dalla V1.4 il titolo segue la lingua dell'app («Ciuchino Level» in italiano, «Donkey Level» in inglese, n. 38). (d) `navigator.share` esiste solo con https: da `file://` il pulsante copia o mostra il link. (e) Con due tocchi rapidi il secondo trova il menu già aperto: l'app copia il link e lo dice, senza danni.
29. **«Dona con PayPal» è provato solo con una pagina finta** (V1.3.2; la prova **non** è stata rifatta con il link nuovo della V1.3.3, n. 33). Chromium del computer, con ogni richiesta verso `https://www.paypal.com/` **intercettata e sostituita** da una pagina vuota: **PayPal non è stato contattato**. Si è controllato che il tocco apra una **scheda nuova** con l'indirizzo **lettera per lettera** quello scritto dall'utente (beneficiario, `no_recurring=0`, titolo con l'emoji, `currency_code=EUR`), che quella scheda non abbia accesso all'app (`window.opener` nullo) e che l'app resti com'era.
    **Non** si sa: come Android apra il collegamento nell'app installata (scheda interna di Chrome, app PayPal se installata, browser predefinito); come appaia la pagina a chi dona (titolo, importo proposto, il testo «Thank you for your…»); se la donazione **arrivi** all'utente; se tornando indietro si ritrovi l'app con le due scelte ancora aperte. Senza rete la pagina non si apre (è un sito esterno e l'app non lo nota). Prova sul telefono: §10.1, n. 10.
30. **Il link PayPal** (V1.3.2; **sostituito nella V1.3.3**, n. 33: quanto segue descrive quello della V1.3.2). È quello scritto dall'utente nel messaggio del 2026-12-05 (20:27), **senza la «{» iniziale e senza la «)» finale**: due segni del messaggio e non del link (con la «)» il codice valuta sarebbe diventato «EUR)»). Il titolo della donazione (`item_name`) è preso **così com'è**: «Thank you for your», un a capo, «Grazie per la tua donazione, mi permette di sviluppare Ciuchino Level e altre applicazioni utili 😍».
    Quel «Thank you for your» resta **a metà frase** (sembra un resto del testo predefinito di PayPal) e **non è stato cambiato**, perché non era stato chiesto: per sistemarlo si modifica la pagina del pulsante di donazione su PayPal (o si scrive un link nuovo) e si cambia l'`href` di `#donateBtn` (§13, n. 14). Il link sta **nell'HTML**, con «&amp;» al posto di «&», e non in una costante JavaScript: `test-i18n.mjs` prende una stringa italiana fuori da `t()` per un testo dimenticato, e il titolo contiene parole italiane. Il collegamento ha `target="_blank"` e `rel="noopener noreferrer"`.
31. **Interpretazioni e piccoli limiti delle due scelte** (V1.3.2; l'utente non ha risposto a domande: non ne sono state fatte, la richiesta era chiara). (a) «TI PIACE CIUCHINO LEVEL» scritto **con il punto interrogativo**, «Ti piace Ciuchino Level?»: nel messaggio non c'era, ma è una domanda. (b) «si apre a sinistra … oppure a destra …» = le scelte compaiono **sotto** il pulsante, **affiancate**, e **restano** aperte finché non si tocca di nuovo il pulsante (non lo sostituiscono, non si chiudono da sole, non si salvano: ad ogni avvio sono chiuse).
    (c) «il tasto dona di paypal» = un pulsante di testo, «Dona con PayPal», con lo stile degli altri; **non** il pulsante giallo ufficiale di PayPal con il suo logo (servirebbe un'immagine di PayPal, e non è stata chiesta). (d) «inviamo il link» = il link **dell'app** (`SHARE_URL`), come nella V1.3.1, e non quello della donazione. (e) Versione **1.3.2** e non 1.4: è una piccola modifica della stessa funzione.
    (f) Aprendo o richiudendo la riga il messaggio di «Dillo ad un amico!» («Link copiato.» / «Copia questo link: …») viene cancellato (una riga in `toggleSupport`, non richiesta; si vede solo con il ripiego). (g) Aprendo, la pagina scorre il minimo necessario (`scrollIntoView({ block: 'nearest' })` con `scroll-margin-bottom`) perché la riga si veda sopra la barra delle schede. (h) A 320 px i due testi vanno a capo su due righe (`text-wrap: balance`; caratteri a 16 px con la spaziatura ridotta, solo per i due pulsanti della riga).
    (i) Cambiando lingua il messaggio del ripiego resta nella lingua di prima, come nella V1.3.1 (n. 28, a).
32. **Il popup dell'asino non è mai stato visto su un iPhone o un iPad veri** (V1.3.3). Le prove (`test-platform.mjs`, `ui_test_ios.py`) usano Chromium del computer che **si finge** un iPhone (390×664 e 320×568, anche in orizzontale 844×390) e un iPad (user agent vecchio e «Mac con schermo a tocco»), più un Pixel, un Mac e un Windows finti: si è controllato che compaia, che stia nello schermo, che l'app sotto sia `inert` e coperta, che un tocco faccia partire il raglio (4,075 s) e che su Android non compaia mai.
    **Non** si sa: come Safari mostri il popup (barra degli indirizzi che cambia l'altezza, tacca e isola, bordi sicuri: il codice usa `window.innerHeight`, `env(safe-area-inset-*)` e `--gate-h`); se il raglio si senta davvero e **con l'interruttore del silenzioso** (`navigator.audioSession.type = 'playback'` esiste da Safari 16.4 e non è provato); se nei Safari più vecchi `inert` manchi (il velo copre comunque l'app); come si comporti dentro l'app aggiunta alla schermata Home; se la tastiera di un iPad resti sull'asino.
    Il riconoscimento dell'iPad che si presenta come Mac (`maxTouchPoints > 1`) è un'**euristica**: un Mac con più di un punto di contatto verrebbe fermato e un iPad con un user agent diverso da quelli noti no. Prova sul telefono: §10.1, n. 11.
33. **Il nuovo link PayPal non è stato provato dall'assistente** (V1.3.3). L'utente ha dato il link nuovo il 2026-12-05 (21:48), ha chiesto di **non fare altri test** («sarebbero inutili e lenti») e ha detto di averlo già provato. L'assistente ha solo controllato, senza browser né rete, che l'`href` di `#donateBtn` e la costante `DONATE` di `ui_test_support.py` siano uguali, lettera per lettera, a quello del messaggio (con «&» scritto «&amp;» nell'HTML) e che il vecchio titolo non sia rimasto. **PayPal non è stato contattato** e `ui_test_support.py` non è stato rilanciato.
    Il titolo (`item_name`) è «Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!»: «**beacoup**» è scritto come nel link dato (in francese: «beaucoup») e **non è stato corretto**, perché è dentro il link (§13, n. 14). Non c'è più l'emoji né il «Thank you for your» lasciato a metà della V1.3.2.
34. **Le prove della V1.3.3: alla consegna non erano state rifatte, alla chiusura stabile sì (tutte).** *Alla consegna* (2026-12-05, 21:48; l'utente aveva scritto «non fare altri test») erano stati eseguiti solo `node tests/run-all.mjs` (332 controlli), `ui_test_ios.py` (31 controlli veri; nei documenti della consegna era scritto 32, vedi sotto), `node tools/build.mjs --check`, `node tools/verify-release.mjs`, il controllo statico del link e quello della sintassi dei file Python. **Non** erano stati rieseguiti i 1.605 controlli nel browser dei 14 file della V1.3.2, `node tests/mutation-check.mjs`, le 30 rotture a mano della V1.3.2 e la prova «in una cartella pulita», e **sei file erano stati cambiati a mano senza rilancio** (`ui_test_support.py`, `_paths.py`, `pwa_test.py`, `ui_test_install.py`, `ui_test_v7.py`, `tools/verify-release.mjs`).
    *Alla chiusura stabile* (2026-12-05, 22:29) l'utente ha chiesto di «eseguire tutti i controlli necessari» prima di consegnare. Sono stati rifatti, sulla cartella di lavoro e poi su un'estrazione pulita dello ZIP: le impronte (31 su 31) e la ricostruzione dai sorgenti (7 file su 7); `node tests/run-all.mjs` (333 controlli); `node tests/mutation-check.mjs` (**38 rotture su 38 rilevate**: le 26 di prima più 12 nuove sul riconoscimento di iPhone e iPad e sul popup, che ora lancia anche `test-platform.mjs`); `python3 tests/ui/mutate-ios.py` (nuovo: **20 rotture del popup su 20 rilevate**, ognuna per il motivo giusto); **tutta** la serie nel browser, `python3 tests/ui/run-ui.py` (**1.636 controlli in 15 file**); le cinque immagini rigenerate da `tools/make_icons.py` con l'immagine rinominata (identiche byte per byte a quelle congelate); la sintassi di tutti i file Node e Python.
    **Un controllo di tempo è fallito una volta, e perché.** Nella prima serie sulla cartella di lavoro (2026-12-05 22:38:30) `ui_test_bray.py` ha dato 62 su 63: «tornato in piano, la conferma arriva dopo 4 secondi» ha misurato **3,931 s** contro un minimo ammesso di 3,95 s. In quel momento il computer stava facendo anche altro per me (comandi lanciati a mano mentre la serie girava); il valore viene da un controllo ogni 25 ms fatto dalla pagina, che col computer occupato ritarda e accorcia l'intervallo misurato. **L'app non è cambiata** (`BRAY_HOLD_MS` è 4000; i 27 controlli dei calcoli sul raglio passano e la rottura «raglio: attesa di 2 secondi invece di 4» è rilevata). Rilanciato **da solo, a computer libero, 2 volte su 2: passato 63 su 63** (prova 1: 63 su 63, 147 s; prova 2: 63 su 63, 147 s). E passato (63 su 63) anche nella serie completa sull'estrazione pulita dello ZIP. Il test **non è stato cambiato**. Resta un controllo sensibile al carico del computer (§10, n. 13): se fallisce di poco, va prima rilanciato da solo.
    **Una lacuna dei test, trovata dalle rotture di prova e chiusa.** La prima volta che è stato lanciato (2026-12-06, 00:19) `node tests/mutation-check.mjs` ha rilevato **37 rotture su 38**: non si accorgeva dell'errore «l'iPod non è più riconosciuto» (nel riconoscimento di `isAppleMobile` tolto il nome «iPod»). Il motivo: l'unico iPod nella tabella di `tests/test-platform.mjs` ha nell'user agent anche «iPhone OS» e passava lo stesso; l'iPod touch della prima generazione, invece, dice solo «iPod» e non «iPhone», e un errore così sarebbe passato inosservato. È stato aggiunto **un controllo** (un iPod touch di prima generazione: `test-platform.mjs` da 27 a 28 controlli, il totale dei calcoli da 332 a 333) e le rotture sono state rifatte: **38 su 38**. **L'app non è cambiata**: `isAppleMobile` riconosceva già quell'iPod (il controllo nuovo passa sulla V1.3.3 così com'è e fallisce solo se si rompe il riconoscimento). Le righe della prima prova sono riportate in `docs/verifiche/2026-12-05_V1.3.3-stabile.md`, §3.2.
    **Una seconda lacuna, nel test del popup nel browser, trovata e chiusa.** La prima volta che sono state lanciate (2026-12-06, 00:20) le rotture del popup (`python3 tests/ui/mutate-ios.py`) ne hanno rilevate **19 su 20**: la numero 10, «il popup finisce dietro la barra delle schede (z-index 1 invece di 60)», faceva passare tutti i 31 controlli di `ui_test_ios.py`. Il motivo: il test controllava solo che il tocco sulle schede finisse sul popup, ma l'app sotto è già «ferma» (`inert`) e non riceve tocchi comunque; un popup finito dietro la barra, con la barra ben in vista (non velata) sopra di lui, non si vedeva. **Nell'app, com'è, il popup sta sopra** (`z-index` 60 contro 5 della barra): la lacuna era del test. Sono stati **rafforzati due controlli esistenti** («non ci si arriva…» sull'iPhone e «iPad: tutte e tre le schede sono coperte…»): ora tolgono per un istante `inert` e verificano che il popup copra la barra anche per ordine di sovrapposizione (`NOINERT` in `tests/ui/ui_test_ios.py`). Il numero dei controlli non cambia (31). Rifatte tutte le rotture: **20 su 20**. Il test rafforzato è stato rilanciato da solo (31 su 31) e poi nella serie completa sull'estrazione pulita dello ZIP. Nella prima passata la serie nel browser (`ui_test_ios.py` compreso) aveva provato la versione di prima del test: stesso numero di controlli.
    **Correzione di un numero della V1.3.3:** i documenti consegnati dicevano che `ui_test_ios.py` ha **32** controlli e che la serie completa ne ha **1.637** (1.605 + 32). I controlli sono **31** e il totale è **1.636** (1.605 + 31). Con ogni probabilità il «32» contava anche la riga finale «TUTTO OK»: nell'uscita del test le righe che **contengono** «OK» sono 32, quelle che **cominciano** con «OK» (i controlli) 31.
    Ambiente, comandi, orari ed esiti: `docs/verifiche/2026-12-05_V1.3.3-stabile.md`. Resta vero che sono **simulazioni su un computer** (n. 32) e che il link PayPal non è stato provato dall'assistente (n. 33).
35. **Interpretazioni e piccoli limiti del popup** (V1.3.3; l'utente non ha risposto a domande: non ne sono state fatte). (a) «iphone o ipad» = iPhone, iPod touch e iPad (anche quello che si presenta come Mac); **Android mai**, qualunque altra parola contenga l'user agent. (b) «non facciamo utilizzare l'app (app rimane in sottofondo, si vede ma non ci si può arrivare)» = sotto l'asino l'app si vede **scurita e un po' sfocata** (velo `rgba(8,14,11,.6)` e `blur(2px)`: scelta dell'assistente), ferma (`inert`, `aria-hidden`) e coperta; il popup non ha pulsante, né Esc, né tocco fuori, e compare a ogni apertura. (c) «quando tocchi l'asino si sente il raglio» = ogni tocco (o Invio e Spazio) fa partire il raglio intero (stesso file di «Ascolta il raglio»).
    (d) Il saltello dell'asino e l'anteprima con **`#iphone`** (in fondo all'indirizzo; compare anche su Android e sul computer) sono **extra non richiesti**: si tolgono con la classe `hop` e con una riga in `init()` (§13, n. 15). (e) L'immagine dell'utente (1243×1265, 2,5 MB) è ridotta a 720×733 (WebP, 114.820 byte; `tools/make_donkey.py`) e l'originale è in `src/assets/originali/`: il file dell'app cresce da 402.771 a 560.461 byte, e l'immagine si decodifica solo quando il popup compare.
    (f) Nell'immagine «whit» sta per «with» e «i only» ha la «i» minuscola: **non corretto** (è un'immagine dell'utente); il testo dell'immagine è in inglese per tutti, anche con l'app in italiano. (g) Chi ha già dei piani salvati in un iPhone non li può più vedere né esportare finché apre l'app da lì. (h) Non è una protezione: si basa sull'user agent, che chiunque può cambiare. (i) La versione è **1.3.3** e non 1.4.

36. **Rinomina del progetto: solo fuori dall'app** (chiusura stabile, 2026-12-05). L'utente ha chiesto di «chiudere questa versione come stabile» e di «rinominare tutto il progetto Ciuchino Camper Level». Si è letto così: il **progetto** (cartella, ZIP, file ufficiale e copie in `archivio/`, immagine originale dell'icona, `package.json`, documenti, commenti degli strumenti) ha il nome nuovo; **l'app, che è la versione stabile, non è stata toccata**. Restano quindi com'erano, dentro l'app: «Camper in Piano» (`<title>`, `<h1>`, piè di pagina «Camper in Piano · versione 1.3.3 · …» e la sua voce inglese, `name` e `short_name` «In Piano» del manifest, commento di `sw.js`); «Ti piace Ciuchino Level?» (`#supportBtn`) con la voce inglese «Like Ciuchino Level?»; il titolo `'Ciuchino Level'` del menu «Condividi» (`shareApp`); e i nomi interni `camper-in-piano.v1`, `camper-in-piano` e `camper-in-piano-v1.3.3` (§0), che non vanno rinominati.
    **Non è stato chiesto all'utente** quale lettura intendesse (la scelta fatta è quella che non cambia nulla all'app e si può rifare); **è la prima cosa da confermare**. Se vuole il nome nuovo anche dentro l'app, è una **nuova versione** (V1.4): lista di controllo in §13, n. 16. Gli archivi in `archivio/` hanno solo cambiato nome (impronte uguali: `SHA256SUMS.txt`).
    **Superato dalla V1.4 (n. 38):** il 2026-12-06 l'utente ha dato il nome definitivo, «Donkey Level», anche dentro l'app, e la lista di §13, n. 16 è stata eseguita con quel nome. Quanto sopra descrive com'era la V1.3.3 stabile.
37. **Il repository GitHub dell'utente e `SHARE_URL`.** L'indirizzo che manda «Dillo ad un amico!» (`SHARE_URL`, `https://tlprogames-blip.github.io/App_Livella_Pva_V2/`) è quello del repository `App_Livella_Pva_V2` dell'utente: **la rinomina del progetto non lo cambia**, l'assistente non può rinominare quel repository e non ne ha creato né toccato alcuno. Se l'utente lo rinominasse, l'indirizzo dell'app cambierebbe e quello vecchio smetterebbe, di norma, di aprirsi (GitHub non reindirizza gli indirizzi dei siti pubblicati: la sua documentazione, «Renaming a repository», dice che tutto il resto è reindirizzato «con l'eccezione degli indirizzi dei siti di progetto»; letta il 2026-12-06): servirebbe una nuova versione con `SHARE_URL` nuovo (e `LINK` in `ui_test_share.py`) e chi ha installato l'app dal vecchio indirizzo dovrebbe reinstallarla dal nuovo.
    I piani salvati stanno nel salvataggio del browser, che è legato al **sito** (`tlprogames-blip.github.io`) e non al percorso: **si pensa** che resterebbero, ma non è stato provato; la copia di sicurezza (Impostazioni) è la garanzia.
    Anche la rinomina in «Donkey Level» (V1.4, n. 38) lascia `SHARE_URL` e il repository com'erano.
38. **Il nome «Donkey Level», anche dentro l'app** (V1.4, 2026-12-06; richiesta dell'utente, 07:52: «rinominiamo il prodotto, l'app e tutti i riferimenti anche dentro le schermate in Donkey Level. Quando tradotto in italiano dentro l'app si legge Ciuchino Level ma se settata in inglese Donkey level. se in qualche parte dell'applicativo non si può tradurre il nome mostrato sarà Donkey Level»). Alle 07:37 l'utente aveva chiesto «Ciuchino Camper Level» come nome dell'app installata, con le domande «riesci a farlo senza rifare test? ci sono pericoli?»; poi ha cambiato idea («ho già visto che è troppo lungo»). **«Ciuchino Camper Level» non è mai entrato nell'app.**
    **Interpretazioni** (scelte dell'assistente sulle parole della richiesta, **non confermate dall'utente**). (a) «tradotto in italiano» / «settata in inglese» = la lingua scelta in Impostazioni; l'app parte sempre in italiano (§11, n. 21). (b) «dove non si può tradurre» = dove il nome è scritto una volta sola e non segue la lingua: il titolo della pagina (`<title>`) e il manifest (`name` e `short_name`, cioè il nome dell'app installata): lì «Donkey Level». (c) «tutti i riferimenti anche dentro le schermate» = l'intestazione, il piè di pagina, il pulsante «Ti piace…?» (anche in inglese: «Like Donkey Level?») e il titolo del menu «Condividi». (d) Il **titolo del menu «Condividi»**, prima fisso («Ciuchino Level»), ora segue la lingua (`t('Ciuchino Level')`): una piccola novità non richiesta, necessaria per dire «Donkey Level» in inglese. (e) Le **icone** non sono state toccate. (f) Il repository GitHub e `SHARE_URL` non cambiano (n. 37).
    **Solo nomi, e c'è la prova.** `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3` applica alla V1.3.3 dodici sostituzioni scritte a mano (8 in `index.html`, 2 nel manifest, 2 nel service worker; ognuna deve comparire il numero di volte dichiarato) e vuole la V1.4 **identica, byte per byte**; le quattro icone devono essere identiche. Quindi i blocchi `CORE`, `PARSERS`, `BRAY`, `PWA`, `SETTINGS` e `PLATFORM` sono quelli già provati a fondo sulla V1.3.3; il blocco `I18N` ha una voce in più (378).
    **Nomi interni: non rinominati.** `camper-in-piano.v1` (chiave del salvataggio) e `camper-in-piano` (campo `app` della copia di sicurezza): un «trova e sostituisci» su «camper-in-piano» avrebbe fatto perdere i piani già salvati sui telefoni e rifiutare le copie di sicurezza già fatte. Dopo l'aggiornamento il testo salvato è identico a prima e una copia della V1.3.3 si ripristina (`tests/ui/upgrade_from_1_3_3.py`, 24 controlli). Il nome della **cache** invece è cambiato (`camper-in-piano-v1.3.3` → `donkey-level-v1.4`): è sicuro, perché il service worker nuovo cancella ogni memoria con un altro nome (la vecchia sparisce, resta solo la nuova, e l'app si apre anche senza rete).
    **Il nome sull'icona cambia in ritardo, e non è provato.** Chi ha già l'app installata (WebAPK) vede il nome nuovo sotto l'icona solo quando Chrome aggiorna l'app installata: secondo la documentazione di Chrome il manifest si controlla al più una volta ogni 24 ore e un cambio di `name` o di `short_name` fa partire quell'aggiornamento, di norma applicato a app chiusa, con il telefono in carica e in Wi-Fi. Con una **nuova installazione** il nome è subito «Donkey Level». Dentro l'app il nome nuovo si vede già alla **seconda apertura** dopo la pubblicazione (l'aggiornamento è «stale-while-revalidate»: la prima apertura scarica la versione nuova e mostra ancora la vecchia; è stato provato in simulazione, con un sito che non tiene niente in memoria). **Niente di tutto questo è stato visto su un telefono vero** (§10.1, n. 12). Se l'icona non si aggiornasse resta la soluzione di disinstallare e reinstallare l'app, **dopo aver fatto la copia di sicurezza** (Impostazioni).
    **Il nome si legge in due modi, per scelta:** «Donkey Level» sotto l'icona e nella scheda del browser, «Ciuchino Level» dentro l'app in italiano. È la regola dell'utente, ma può sembrare un'incoerenza: se non gli piacesse, i punti da cambiare sono il manifest e il `<title>`.
    **L'intestazione ci sta.** Con il nome lungo «Ciuchino Camper Level» (21 lettere; una bozza scartata, la cui misura non è nel pacchetto) il titolo andava a capo sotto i 412 px e l'intestazione si allungava di circa 35 px (da 51 a 86); con «Ciuchino Level» e «Donkey Level» **non è mai più alta di prima** (`tests/ui/layout_rename_check.py`, 58 controlli: 320, 360, 390, 412 e 448 px, italiano e inglese, e in orizzontale con tutti gli 11 testi del segnalino). In inglese a 320 e 360 px l'intestazione va ancora a capo (86 px), **come nella V1.3.3**.
    **Prove: che cosa è stato rifatto e che cosa no.** Rifatti: il confronto con la V1.3.3, le 32 impronte, la ricostruzione, le 5 immagini, la sintassi, i 333 controlli dei calcoli, le 38 rotture del codice, **1.290 controlli nel browser in 10 file su 15**, l'aggiornamento (24) e l'intestazione (58). **Non rifatti:** `ui_test_ext` (84), `ui_test_bray` (63), `ui_test_neon` (46), `ui_test_golandscape` (44) e `ui_test_v13` (112), cioè 349 controlli che non leggono i nomi, e le 20 rotture del popup (`tests/ui/mutate-ios.py`): l'utente aveva chiesto «riesci a farlo senza rifare test?» (e, per la V1.3.3, «non fare altri test (sarebbero inutili e lenti)»); la scelta di quali prove saltare è dell'assistente, e il confronto byte per byte dice che il codice è lo stesso. **Per questo la V1.4 non è dichiarata «stabile»**: per farlo basta rilanciare `python3 tests/ui/run-ui.py` e `python3 tests/ui/mutate-ios.py` (circa 25 minuti in tutto, a computer libero). Esiti, orari e ambiente: `docs/verifiche/2026-12-06_V1.4.md`.
    **Rimasto com'era:** le schermate in `docs/screenshots/` (mostrano ancora «Camper in Piano»), le voci storiche dei documenti, e tutto ciò che nella V1.3.3 e prima non era stato provato su un telefono vero (n. 32 e 33).

### 10.1 Prova sul campo consigliata (non ancora eseguita)

1. Su un terreno già in piano (verificato con livella a bolla): memorizzare un piano; controllare che beccheggio e rollio siano ≈ 0° e il banner sia verde.
2. Su una leggera pendenza nota (rampa di un cuneo sotto una ruota, per esempio): controllare i segni con «Prova dei segni» in Diagnostica e che bolla e numeri vadano dalla parte giusta.
3. Mettere i cunei consigliati uno per volta: verificare che il camper arrivi in piano entro la tolleranza e **annotare**: quanto è servito, se il consiglio era troppo alto o troppo basso, come si è mossa la sospensione
   (serve per capire se «un cuneo inclina di h/2» vale sul camper vero).
4. Con il WitMotion: collegare via Bluetooth, guardare la diagnostica («byte ricevuti», «misure accettate»), poi memorizzare un piano con il sensore e ripetere i punti 1-3.
5. Provare la vista orizzontale a schermo fisso sul monitor in cast e il raglio dopo 4 secondi di verde.
6. **(V1.2)** Neon: su un terreno molto inclinato (oltre cunei + 15 cm) controllare che il banner dica «Non è possibile mettere in piano» e che il neon sia rosso e **leggibile** anche al sole e sul monitor in cast; avvicinarsi a un terreno migliorabile (arancione, con le ruote);
   salire sui cunei e vedere il neon spegnersi quando la bolla è in tolleranza. Annotare se 15 cm sono troppi o troppo pochi per questo camper.
7. **(V1.2)** Lingua e icona: cambiare lingua in Impostazioni e scorrere le tre schede; toccare l'icona in alto a destra del disegno con il telefono in verticale, ruotarlo, e tornare a «Verticale».
8. **(V1.3)** Le due domande: con il telefono nel posto che si usa di solito, toccare l'icona, rispondere «A sinistra» (o «A destra») girando il telefono davvero da quel lato e controllare con «Prova dei segni» in Diagnostica (o con un cuneo sotto una ruota) che beccheggio e rollio vadano dalla parte giusta;
   rifarlo dall'altro lato; tornare in verticale e controllare che «Parte alta del telefono verso» dica Cabina. In Impostazioni sfiorare il cursore della tolleranza mentre si scorre: deve comparire «Salvare la nuova tolleranza?» e «Non salvare» deve lasciare tutto com'era.
9. **(V1.3.1)** Il pulsante (dalla V1.3.2 si chiama «Dillo ad un amico!» e sta dentro le due scelte, n. 10) e la prova dell'aggiornamento: (a) in Impostazioni toccare «Ti piace Ciuchino? Dillo ad un amico!» → deve aprirsi il menu «Condividi» di Android con il link; scegliere WhatsApp (o altro), controllare che arrivi il link giusto e che aprendolo si veda l'app;
   (b) dopo aver pubblicato la 1.3.1, aprire l'app installata più volte nel giro di ore e annotare quando compare «versione 1.3.1» in fondo a Impostazioni (§10, n. 26). **Fatto dall'utente**: si è aggiornata dopo averla chiusa (§10, n. 26).
10. **(V1.3.2)** Le due scelte: (a) in Impostazioni toccare «Ti piace Ciuchino Level?» → sotto devono comparire, affiancate, «Dona con PayPal» a sinistra e «Dillo ad un amico!» a destra, **sopra la barra delle schede**; toccare di nuovo il pulsante → si chiudono;
    (b) toccare «Dona con PayPal» → deve aprirsi la pagina di donazione PayPal dell'utente (**senza completare il pagamento**, se non si vuole donare davvero); annotare **come** Android la apre (scheda interna di Chrome, app PayPal, browser), come appaiono il titolo («Thank you for your…»), la valuta e l'importo, e se il tasto «indietro» riporta all'app con le due scelte ancora aperte;
    (c) toccare «Dillo ad un amico!» → deve aprirsi il menu «Condividi» di Android con il link (come al n. 9 a); (d) facoltativo: una donazione vera, per vedere se arriva all'utente; (e) dopo aver pubblicato la 1.3.2, aprire l'app installata (chiusa e riaperta) e controllare che in fondo a Impostazioni compaia «versione 1.3.2».
11. **(V1.3.3)** Il popup dell'asino e il link nuovo: (a) su un **iPhone** (e su un **iPad**, se c'è): aprire l'app da Safari → deve comparire l'asino con gli occhiali da sole, **tutto dentro lo schermo** (con la barra degli indirizzi che si nasconde e riappare, in verticale e in orizzontale), con l'app scurita sotto e **niente che si possa toccare**;
    (b) toccare l'asino → deve partire il raglio, **anche con l'interruttore del silenzioso e con il volume basso**: annotare che cosa succede; toccarlo di nuovo e, sull'iPad, provare Invio, Spazio e Tab; (c) provare anche l'app aggiunta alla schermata Home; (d) su Android (Pixel) controllare che il popup **non compaia mai** e che l'app funzioni come prima; con `#iphone` in fondo all'indirizzo deve comparire anche su Android;
    (e) toccare «Dona con PayPal» → deve aprirsi la pagina con il titolo «Grazie mille - Thank you so much - …» e la valuta giusta (l'utente l'ha già provato, §10, n. 33); (f) dopo aver pubblicato la 1.3.3, aprire l'app installata (chiusa e riaperta) e controllare che in fondo a Impostazioni compaia «versione 1.3.3».
12. **(V1.4)** Il nome nuovo sul telefono: (a) **installare da zero** l'app (o su un secondo telefono): l'icona e il nome sotto l'icona devono dire «Donkey Level»; aprirla: in italiano l'intestazione dice «Ciuchino Level», in inglese «Donkey Level»; (b) **sull'app già installata** (con la V1.3.3): dopo aver pubblicato la V1.4, aprirla due volte (la seconda dopo averla chiusa) e annotare quando compare «versione 1.4» e quando cambia il nome sotto l'icona (può volerci più di un giorno: §10, n. 38); (c) in Impostazioni, «Ti piace Ciuchino Level?» › «Dillo ad un amico!»: il titolo del menu «Condividi» deve seguire la lingua dell'app; (d) controllare che i piani già salvati ci siano ancora dopo l'aggiornamento (e fare **prima** la copia di sicurezza).

---

## 11. Decisioni progettuali da non cambiare senza una motivazione

Ogni voce dice **che cosa** e **perché**. Cambiarle è lecito, ma con una motivazione scritta nel CHANGELOG e rieseguendo tutti i test.

1. **Un solo file HTML, nessuna libreria, nessuna rete in funzione.** L'app deve aprirsi anche senza segnale (campeggio, montagna) e potersi copiare e pubblicare ovunque (GitHub Pages dell'utente). Font e raglio sono incorporati in base64.
2. **La logica pura sta nei blocchi con marcatori e non tocca il DOM.** È ciò che rende possibili i test matematici senza browser. Non spostare codice dentro/fuori dai blocchi senza aggiornare i test.
3. **Riferimento del camper X avanti, Y sinistra, Z su; beccheggio > 0 = muso su; rollio > 0 = sinistra su.** Tutte le formule, i test e i testi lo presuppongono. I segni sono provati con 4 orientamenti × 2 assi.
4. **Modello a sospensione cedevole** (un cuneo alto `h` inclina `h/2` su entrambi gli assi). Nasce da un'osservazione dell'utente: «a volte basta un solo cuneo per alzare una sola ruota e si mette a posto tutto».
   Un modello rigido (una ruota = un solo asse) dava consigli sbagliati. Se si cambia modello, cambiano `rawW`, `dr/dp` e tutti i test fisici.
5. **Mai più di 2 ruote nel calcolo esatto, mai la ruota opposta alla più bassa**; il terzo cuneo solo come raffinamento con gradini non uniformi. Minimizza i cunei da maneggiare.
6. **Opzioni cunei: solo 2 o 3** (il 4 è stato tolto: non serve). Impostazioni vecchie con 4 valgono 3.
7. **Arrotondamento sempre per eccesso** (richiesta esplicita dell'utente: «per non suggerire un rialzo insufficiente»). Lo scarto verso il gradino sotto è ammesso solo nel compromesso di §3.7. Tutte le costanti `FIT, SHORT_E,
   W_SHORT, W_WEDGE, W_OUT, OUT_TIER, MARGIN, W_MARG` e la soglia di memoria `0,15` sono state scelte con simulazioni (`tools/study-advice.mjs`): cambiarle richiede di rifare lo studio e i test di `test-core.mjs`.
8. **Isteresi 1,25 × tolleranza**, **soglia di movimento 0,5° / 0,3 m/s²**, **finestre 800/1200/2000 ms**, **criteri di memorizzazione 0,35° / 0,25 m/s² / `uz ≥ 0,9`**: tarati per non sfarfallare e per non memorizzare un piano mentre si muove.
9. **Correzione del piano con rotazione minima senza imbardata (`alignToZ`).** È semplice e stabile; richiede che il telefono sia rivolto in una delle 4 direzioni (§5).
10. **Dati nel telefono (`localStorage`) e copia di sicurezza a testo.** Nessun server, nessun account. Chiavi e formato (`camper-in-piano.v1`, `app: 'camper-in-piano'`, `v: 2`) non vanno rinominati: la V1.0 deve poter leggere i dati delle versioni precedenti. Dalla V1.3 si aggiunge un campo, `dv` (versione dei dati), che le versioni precedenti ignorano.
11. **Il «piano» si memorizza con il camper già in piano e il telefono fermo**, con conto alla rovescia di 3 s e misura di 2 s.
12. **Raglio: 4 s di verde costante e camper fermo; si ripete solo dopo aver lasciato il verde per 2 s.** È la funzione chiesta dall'utente («confermare dopo 4 secondi di bolla verde costante»). L'audio parte solo dopo un tocco (regola del browser).
13. **Vista orizzontale a schermo fisso:** palco 960 × 352–500 scalato, una sola schermata che non scorre, schermo intero se possibile. Richiesta dell'utente per il monitor del camper in cast.
14. **Percorsi relativi, service worker *stale-while-revalidate*, `index.html` come nome del file.** Funziona in una sottocartella; per aggiornare tutti i telefoni si cambia il nome della cache.
15. **L'interfaccia nasce in italiano e il testo italiano è la chiave delle traduzioni** (V1.2: inglese a scelta); pensata per il telefono (pulsanti grandi, caratteri leggibili, tema chiaro/scuro).
16. **Regole di collaborazione dell'utente (per chi lavora al progetto con un assistente):** rispondere in italiano e in modo conciso; dire con onestà ciò che è solo simulato e non provato su hardware vero; **non creare repository GitHub né pubblicare/ospitare nulla senza il suo permesso**;
    tenere le modifiche piccole, additive, provate e motivate; non riscrivere codice che funziona.
17. **Un modello di cunei si descrive con i gradini su cui poggia la ruota, non con l'altezza totale.** L'altezza totale dei cunei Fiamma comprende il fermo di fine corsa (circa 3 cm) e la ruota non ci sale: nei disegni 14 e 20 cm non sono gradini.
    Il calcolo sceglie fra altezze su cui la ruota può davvero stare; usare l'altezza totale farebbe consigliare un gradino che non esiste. Aggiungere un modello è quindi una riga in `WEDGE_PRESETS` e non tocca il calcolo (V1.1).
18. **Con il neon rosso l'app non dà consigli** (richiesta esplicita dell'utente, 2026-12-05: «quando il neon è rosso indica NON È POSSIBILE METTERE IN PIANO anziché indicare quante ruote e quanto alzare. Solo con piano sufficientemente adattabile, quindi solo con neon arancione, indica quante ruote alzare»).
    Banner, ruote disegnate, elenco e avvisi sui cunei seguono tutti `neonKind` (stato `stop` di `renderCore`); `test-neon.mjs`, `ui_test_neon.py` e le mutazioni lo proteggono. Non si fa tornare un consiglio con il rosso senza una nuova richiesta.
19. **Soglia del neon = gradino più alto + `NEON_MARGIN` (15 cm), isteresi `NEON_HYST` (2 cm), luce con ritardo di 0,3 s (accensione) e 0,6 s (cambio di colore), spento in piano.** Nasce da «aggiungiamo alla misura 15 cm di tolleranza» e da un'interpretazione (§10, n. 19).
    La decisione sta in `CORE` (pura, testabile); i ritardi riguardano solo la luce (§8). La soglia segue il modello di cunei: non va mai scritta come numero fisso.
20. **Il neon è un livello a parte, dietro il disegno, che non occupa spazio e non prende i tocchi; dell'animazione cambia solo l'opacità.** Così non sposta nulla (verificato in `ui_test_neon.py`, anche in orizzontale), non costa layout e si spegne con una dissolvenza. Rispetta «riduci movimento».
21. **Lingua: si parte in italiano, nessun rilevamento automatico; `settings.lang` si conserva con «Ripristina impostazioni» e con la copia di sicurezza.** La lingua è una scelta della persona, come la vista: cambiare telefono o lingua del telefono non deve cambiarla da sola. Un valore salvato sconosciuto vale `it`.
22. **Ogni testo nuovo ha la sua traduzione, e lo controlla un test.** `t('testo italiano')` per ogni testo dell'interfaccia e una voce in `EN` per ognuno. `test-i18n.mjs` e `ui_test_lang.py` falliscono se ne manca una, se un segnaposto non coincide o se resta una parola italiana.
    Nessuna stringa italiana nuova fuori da `t()`, da `M()` o dalla pagina fissa.
23. **L'icona dell'orizzontale non ha una logica sua:** richiama `requestView('land')` (V1.2: `setView('land', true)`), la stessa funzione di Impostazioni › *Orizzontale fisso*. Una sola strada verso la vista fissa e lo schermo intero, quindi un solo punto da provare e da correggere.
24. **La tolleranza si salva solo dopo una conferma** (richiesta dell'utente, 2026-12-05: il cursore si sposta per errore mentre si scorre la pagina). Il cursore non scrive in `S.settings` e non salva a ogni `input`: solo «Salva» lo fa. «Non salvare» è la scelta preselezionata e quella di Esc e del tocco fuori. Non tornare a salvare a ogni spostamento senza una nuova richiesta.
25. **Tornando in verticale «Parte alta del telefono verso» è sempre Cabina** (richiesta dell'utente, 2026-12-05), ma solo quando si passa da orizzontale a verticale con il telefono come sensore (`setView`): mai al riavvio, mai ripristinando una copia, mai con un sensore esterno. La risposta della domanda dell'orizzontale e questo ritorno sono i soli punti che cambiano `S.orient` da soli.
26. **Il vecchio predefinito 0,6° passa a 0,7° una volta sola, e solo con `dv`.** `migrateTol` guarda il campo `dv` dei dati: senza `dv` (V1.2 o prima) e con tolleranza **esattamente** 0,6 la porta a 0,7; con `dv` ≥ 1 non tocca niente, così uno 0,6° scelto a mano dopo resta. Il valore 0,6 senza `dv` non si distingue da una scelta a mano: è un'interpretazione (§10, n. 24).
    Se un giorno servisse un'altra migrazione si alza `DATA_VER` e si scrive la nuova regola accanto a questa; non si cambia il significato di `dv = 1`.
27. **Ogni domanda all'utente passa da `openDialog`**, con un'uscita sicura (`cancel`) che non cambia niente. Una sola finestra, già accessibile (ruolo, fuoco, Esc, `inert`, tocco fuori ritardato, tema chiaro/scuro) e già provata: non si scrive una seconda finestra per ogni nuova domanda. Ogni testo nuovo ha la sua traduzione (n. 22).
28. **La V1.3.1 non contiene codice di aggiornamento automatico e non tocca altro che il pulsante** (richiesta dell'utente, 2026-12-05: la prova serve a vedere che cosa fa già il meccanismo esistente). Se un giorno si volesse aggiungere un avviso «versione nuova» o un controllo esplicito (per esempio `registration.update()`), sarebbe una **nuova versione** con una sua richiesta, e conviene rileggere prima l'esito della prova (§10, n. 26).
29. **Il pulsante in fondo a Impostazioni apre due scelte e non fa niente da solo** (V1.3.2): un tocco apre o richiude la riga (`toggleSupport`); «Dona con PayPal» è un semplice collegamento HTML (`<a target="_blank" rel="noopener noreferrer">`, nessun codice) e «Dillo ad un amico!» è `shareApp`, come nella V1.3.1. Il link della donazione sta nell'HTML (`#donateBtn`) e **non** in JavaScript (§10, n. 30); lo stato aperto/chiuso non si salva. Non è stato aggiunto altro, nemmeno un codice di aggiornamento (l'utente ha visto che il meccanismo esistente basta, §10, n. 26).
30. **Il popup dell'asino ferma l'app e non si chiude** (V1.3.3, richiesta dell'utente, 2026-12-05: «Se appare l'asino non facciamo utilizzare l'app (app rimane in sottofondo, si vede ma non ci si può arrivare su iphone)»). Nessun pulsante di chiusura, nessun Esc, nessun tocco fuori, nessuna scelta ricordata: se un giorno si volesse permettere l'uso su iPhone, sarebbe una **nuova versione** con una sua richiesta (e prima andrebbe provata sul telefono la parte iOS dell'app, che non lo è mai stata, §10, n. 4). Il riconoscimento sta nel blocco puro `PLATFORM` (`isAppleMobile`), provato dai test Node senza browser: ogni nuovo user agent da riconoscere o da escludere si aggiunge alla tabella di `tests/test-platform.mjs`. **Android non deve mai essere fermato**: il controllo «Android» viene per primo e un test lo verifica (anche per un user agent che nomina «iPhone»). L'anteprima `#iphone` serve a vedere il popup; non è una funzione dell'app.
31. **Una versione chiusa non si modifica** (decisione della chiusura stabile, 2026-12-05, per la V1.3.3; vale per la V1.4 e per ogni versione dopo di lei). Non si cambia nemmeno un byte del file ufficiale, di `release/`, `src/template.html`, `src/pwa/`, `src/assets/` e `src/fonts/` (le 32 impronte di `SHA256SUMS.txt`; per la V1.3.3 erano 31 e il file ufficiale si chiamava `CiuchinoCamperLevel_V1.3.3.html`, oggi `archivio/DonkeyLevel_V1.3.3.html`). Ogni cambiamento dell'app — anche solo un testo, anche solo il nome — è una **nuova versione**, preparata in una **cartella nuova** copiando questa; la versione chiusa va in `archivio/` della nuova, con il suo nome e le sue impronte (la V1.4 l'ha fatto con la V1.3.3, che vi sta **senza cambiarla**: `tools/verify-rename.mjs` lo prova). Così si può sempre tornare a una versione che funziona (com'è stato per V1.3.1 → V1.3.2 → V1.3.3 → V1.4, dove ogni versione è rimasta intatta).
32. **Il nome del prodotto: tre posti, due lingue; i nomi interni non si toccano** (V1.4, richiesta dell'utente, 2026-12-06). Dentro l'app il nome è il **testo italiano «Ciuchino Level»** con la sua voce in `EN` («Donkey Level»): chi aggiunge un testo che contiene il nome lo scrive in `t('…')` o nell'HTML e aggiunge la voce, come per ogni testo (§13, n. 8; la voce `'Ciuchino Level': 'Donkey Level'` esiste già). Dove il nome non si traduce (manifest e `<title>`) è sempre **«Donkey Level»**, e non si chiede alla pagina di tradurli. I **nomi interni** (`camper-in-piano.v1`, `camper-in-piano`) **non** si rinominano insieme al nome del prodotto: contengono i dati dell'utente (§0; §10, n. 38). Se un giorno servisse davvero cambiarli, sarebbe una **migrazione dei dati** (leggere la chiave vecchia, scrivere la nuova, accettare i due valori di `app` nelle copie di sicurezza) con la sua richiesta e le sue prove, non una rinomina.

---

## 12. Test e verifiche

Tutti i test leggono l'app **congelata** in `release/index.html`. Si lanciano dalla cartella principale.

**Test dei calcoli (senza browser, solo Node ≥ 18): `node tests/run-all.mjs` → 333 controlli** (333 nella V1.3.3 stabile e nella V1.4; 332 alla consegna della V1.3.3, 305 nella V1.3, nella V1.3.1 e nella V1.3.2, 289 nella V1.2, 247 nella V1.1, 235 nella V1.0)

| File | Controlli | Che cosa verifica |
|---|---|---|
| `test-core.mjs` | 133 (121 nella V1.0) | rotazione `alignToZ`; mappatura telefono→camper (4 orientamenti × 2 assi a 5°) e sua inversa; angoli; modello fisico indipendente (minimi quadrati) di una e due ruote sollevate; soluzione esatta `R+P`/`|R−P|`; arrotondamento (`liftFor`, `roundUp1`, casi al limite e con rumore 1e-9); tolleranza e «in piano» (8000 casi); mai la ruota alta, mai più dei cunei disponibili; ogni altezza proposta è un gradino vero (4257 casi); confronto con una ricerca a forza bruta su TUTTE le combinazioni; i 6 modelli, i loro nomi, id e altezze (almeno due gradini ciascuno); **sezione 18 (V1.1): Jumbo 1° di beccheggio, 1° di rollio e 3° («oltre»), Premium 3° e 4°, e il confronto fra metà del primo gradino e la tolleranza**; cunei manuali e rampa; 2 e 3 cunei; un cuneo solo (buca sotto una ruota, 200 casi); dosso; oltre il cuneo; memoria del consiglio (rumore ±0,5 mm sul confine: 181 cambi senza memoria, 0 con memoria); anello chiuso: ogni terreno raggiungibile arriva in piano in ≤ 3 letture (15.681 prove), un cuneo alla volta in ≤ 5 |
| `test-ext.mjs` | 43 | i 24 montaggi validi e le 12 coppie di assi non valide; sensore piatto, capovolto, montato di taglio; piano memorizzato con ogni montaggio; normalizzazione degli UUID; lettura del testo (riga spezzata fra notifiche, unità automatiche g/m/s²/mg, colonne saltate, intestazioni, righe lunghissime); WitMotion (pacchetti da 20 e 11 byte, somma di controllo, pacchetti spezzati o doppi, byte spuri, rumore casuale); personalizzato (interi e decimali, little/big endian, offset, notifica corta, NaN) |
| `test-bray.mjs` | 27 | i 4 secondi, il riarmo di 2 s, le pause oltre 1 s, il movimento, l'opzione spenta, audio bloccato (il raglio resta «dovuto»), ingressi casuali (con un orologio finto, senza attese vere) |
| `test-pwa.mjs` | 44 | lettura del manifest e diagnosi (nome, `start_url`, `scope`, `display`, icone 192/512, maskable) |
| `test-neon.mjs` | 24 (nuovo, V1.2) | `neonKind` e `neonNeed`: margine 15 e isteresi 2; in piano → spento anche se prima era rosso; soglie con cunei a mano e con Level Up, Jumbo e Premium; isteresi (da rosso si torna arancione solo sotto soglia − 2 cm); ±9° a passi di 0,3° con soli tre esiti possibili; con il rosso nessuna combinazione di cunei «ci sta» e il confine è esatto per quattro modelli; entro la tolleranza il neon è sempre spento |
| `test-i18n.mjs` | 18 (V1.2) | il dizionario inglese: ogni testo italiano del codice, delle tabelle (modelli, orientamenti, ruote, sorgenti…), del manifest e della pagina ha la sua voce; nessuna voce inutilizzata, doppia o vuota; segnaposto `{nome}` uguali nelle due lingue; nessuna traduzione uguale all'italiano (salvo nomi propri) o con parole italiane; apostrofi e virgolette curvi; nessun testo italiano dimenticato fuori da `t()`; lingua predefinita italiano e nessun `navigator.language`; avviso senza JavaScript bilingue; singolare e plurale delle ruote; messaggio del rosso nelle due lingue; **(V1.4)** il dizionario ha 378 voci e il vecchio nome «Camper in Piano» non è più fra i testi che restano uguali in inglese |
| `test-settings.mjs` | 16 (nuovo, V1.3) | il blocco `SETTINGS`: tolleranza predefinita 0,7° (e il resto dei valori uguale alla V1.2), `DEFAULTS` non modificabile, il cursore raggiunge 0,7°, testo fisso `±0,7°`; `migrateTol` (dati senza `dv` con 0,6 → 0,7; con `dv` ≥ 1 resta 0,6; ogni altro valore resta com'è; `dv` strani contano come vecchi); `landOrient` (`left`/`right`, tutto il resto → nessun cambio); `PORTRAIT_ORIENT = 'front'` e valori tra gli orientamenti dell'app |
| `test-platform.mjs` | 28 (nuovo, V1.3.3; 27 alla consegna, **uno in più alla chiusura stabile**: un iPod touch di prima generazione, il cui user agent dice «iPod» e non «iPhone»; l'aveva fatto trovare la rottura «l'iPod non è più riconosciuto») | il blocco `PLATFORM` (`isAppleMobile`): una tabella di user agent scritti a mano nella forma di quelli veri (non copiati da un telefono vero): **Android mai** (Pixel, Samsung, tablet, e un Android con «iPhone» nell'user agent), iPhone con Safari, Chrome e Firefox, iPod, iPad vecchio, iPad moderno (Mac con tocco) e iPhone con «sito desktop» **sempre**, Mac, Windows e Linux senza tocco **mai**, dati mancanti; l'immagine incorporata è un WebP con trasparenza di 720×733 e pesa fra 60 e 200 KB; la chiamata in `init()` c'è una volta sola; il popup è nascosto nell'HTML e ha un solo pulsante |

**Controllo «a mutazioni»: `node tests/mutation-check.mjs`.** Rompe di proposito il codice in una copia temporanea (**38 modifiche**) e verifica che almeno un test fallisca; prima prova la copia intatta, che deve passare. Le 13 della V1.0: segno del rollio, asse del beccheggio, orientamento «cabina»,
piano ignorato, arrotondamento per difetto, gradino insufficiente accettato, peso della mancanza azzerato, limite di 2 cunei ignorato, ripartizione rollio/beccheggio, tolleranza ignorata, fondoscala e somma di controllo WitMotion, attesa del raglio. Le 8 della V1.2:
margine del neon di 10 cm invece di 15, nessuna isteresi tra rosso e arancione, neon acceso anche in piano, soglia che ignora l'altezza dei cunei, rosso e arancione scambiati, traduzione mancante, segnaposto sbagliato in una traduzione, traduzione rimasta in italiano. Le 5 della V1.3: tolleranza predefinita di nuovo 0,6°, anche i dati nuovi con 0,6° passano a 0,7°, ogni tolleranza dei dati vecchi diventa 0,7° (non solo 0,6°), «A sinistra» e «A destra» scambiati, la parte alta che non torna verso la cabina. Le 12 della V1.3.3 (riconoscimento di iPhone e iPad e popup; `test-platform.mjs` ora è fra i file lanciati): Android non escluso per primo, iPod, iPhone o iPad «all'antica» non riconosciuti, iPad moderno (Mac con tocco) non riconosciuto con la soglia a 5, un Mac con un solo punto di contatto fermato (soglia a 0), un Mac senza tocco fermato, nome del sistema letto solo dall'user agent, avvio non più collegato al riconoscimento, anteprima `#iphone` tolta, popup che parte aperto, immagine dell'asino rovinata.
Nella V1.3, nella V1.3.1 e nella V1.3.2: **26 su 26 rilevate** (21 su 21 nella V1.2, 13 su 13 nella V1.0 e nella V1.1). **Sulla V1.3.3 stabile: 38 su 38 rilevate** (2026-12-05; alla consegna della V1.3.3 non era stato rilanciato, §10, n. 34). **Sulla V1.4: 38 su 38 rilevate** (2026-12-06; le stesse rotture, nessuna nuova). Non modifica `release/`.

**Prove di rottura a mano della V1.3.2** (lo script non fa parte del pacchetto; non toccano `release/`): in una copia temporanea di `release/index.html` si rompe l'app in un punto e si lancia il test nel browser che deve fallire **per il motivo giusto**. **30 su 30 rilevate**: 9 sulla condivisione (link sbagliato di una lettera, senza la barra finale, con http, menu chiuso trattato come errore, tocco non collegato, messaggio sbagliato dopo la copia, un dato in più inviato, messaggio vuoto che occupa spazio, ripiego senza la copia) e 21 sulle scelte e su PayPal (una lettera diversa nel beneficiario, la «)» in fondo, `no_recurring` o la valuta cambiati, senza `target` o senza `rel`, scelte non chiuse all'avvio, pulsante non collegato o che non cambia mai stato, `aria-expanded` o `aria-controls` sbagliati, ordine invertito, una colonna sola, spazio sbagliato, messaggio che non sparisce, senza scorrimento o con troppo scorrimento, testo inglese o italiano sbagliato, piè di pagina vecchio, «Dona» che attiva anche la condivisione). **Una all'inizio non veniva rilevata** («senza scorrimento»): il test partiva sempre dal fondo della pagina, dove la riga si vede anche senza scorrere. Ho aggiunto la prova che mancava (il pulsante appena sopra la barra delle schede: 16 controlli in più, da 130 a 146) e la rottura è stata rilevata; ho aggiunto anche «scorre troppo». Le altre 28 le avevo provate col test di prima: con quell'aggiunta il test ha solo più controlli, non meno. Per rifarle: si cambia una volta sola un pezzo di testo nella copia e si guarda quale controllo fallisce (`ui_test_share.py` o `ui_test_support.py`).

**Rotture di prova del popup nel browser: `python3 tests/ui/mutate-ios.py`** (nuovo nella chiusura stabile; **fa parte del pacchetto**, ma non di `run-ui.py` perché dura circa 7 minuti). Come per la V1.3.2: in una copia temporanea di `release/index.html` si rompe l'app in un punto e si lancia `ui_test_ios.py`, che deve fallire **per il motivo giusto** (ogni rottura dichiara una parte del nome del controllo che deve scattare); prima si prova la copia intatta. **20 su 20 rilevate**: popup sempre acceso o mai acceso; app non più `inert` o non più `aria-hidden`; popup che si chiude toccando lo sfondo; tocco sull'asino non collegato, senza audio preparato o senza `playBray()`; immagine non assegnata; popup dietro la barra delle schede (`z-index`); sfondo opaco; asino troppo piccolo, enorme sull'iPad o fuori dallo schermo in orizzontale; iPad moderno non riconosciuto; Mac fermato; `#iphone` non riconosciuto; nome inglese sbagliato; una impostazione scritta fra i dati salvati; asino che dopo il primo tocco non risponde più. Su 20 rotture, ognuna ha fatto scattare proprio il controllo dichiarato; **alla prima prova erano 19 su 20** (la n. 10) e il test è stato rafforzato (§10, n. 34). **Sulla V1.4 non sono state rifatte** (§10, n. 38).

**Test nel browser (Python + Playwright + Chrome): `python3 tests/ui/run-ui.py`** — **1.639 controlli** in 15 file (1.636 nella V1.3.3, 1.605 in 14 file nella V1.3.2, 1.461 in 13 file nella V1.3.1, 1.359 in 12 file nella V1.3, 1.244 in 11 file nella V1.2, 974 in 8 file nella V1.1; **sulla V1.3.3 stabile eseguiti tutti: 1.636 su 1.636**, §10, n. 34; **sulla V1.4 ne sono stati rieseguiti 1.290 su 1.639, in 10 file su 15**, §10, n. 38; il nuovo della V1.3.3 è `ui_test_ios`, il nuovo della V1.3.2 è `ui_test_support`, il nuovo della V1.3.1 è `ui_test_share`, il nuovo della V1.3 è `ui_test_v13`; nella V1.2 erano nuovi `ui_test_neon`, `ui_test_golandscape` e `ui_test_lang`), circa 18 minuti (hanno un po' di rumore casuale: vedi §10, n. 13).
Aprono l'app con Chrome, muovono sensori finti (telefono simulato, Bluetooth e porta seriale finti) e controllano cosa si vede: schermate principali, vista orizzontale su molte dimensioni di schermo, sensori esterni, raglio, pannello di installazione,
impostazioni dei cunei (`ui_test_v7`), il neon, l'icona, l'inglese, le due domande della V1.3, il pulsante «Condividi» della V1.3.1 e le due scelte della V1.3.2 («Dillo ad un amico!» con un menu e degli appunti finti, «Dona con PayPal» con una pagina PayPal finta: tabella sotto), il popup dell'asino della V1.3.3 (con un Chromium che si finge iPhone e iPad), PWA su un server locale con uso senza rete, PWA in una sottocartella. Salvano schermate in `tests/ui/_out/` (cartella non inclusa nel pacchetto).

| File | Controlli | Che cosa verifica |
|---|---|---|
| `ui_test2.py` | 60 | livella senza sensori, riepilogo dei piani, schermate di base |
| `ui_test_land.py` | 469 | vista orizzontale a schermo fisso su molte misure e negli stati peggiori: niente scorrimento, niente fuori dal palco, niente sovrapposizioni; impostazione (con la domanda sul lato di rotazione dalla V1.3), ritorno, invito a ruotare |
| `ui_test_ext.py` | 84 | sensori esterni Bluetooth e USB (finti): pannelli, stati, messaggi, diagnostica |
| `ui_test_bray.py` | 63 | raglio di conferma: file incorporato, tempi, riarmo, opzione |
| `ui_test_install.py` | 119 | pannello «Installa come app»: controlli, avvisi, stati |
| `ui_test_v7.py` | 132 | impostazioni dei cunei, modelli, consigli visti nella pagina, «oltre il cuneo» |
| `pwa_test.py`, `pwa_subpath_test.py` | 20, 27 | PWA su un server locale con uso senza rete; installabilità in una sottocartella (come GitHub Pages) |
| `ui_test_neon.py` | 46 | **(V1.2)** neon rosso/arancione/spento; testi e ruote con il rosso; periodi 2,4 e 5,2 s; nessun tocco intercettato, nessuno spostamento; confini e isteresi; modelli di cunei; «riduci animazioni» |
| `ui_test_golandscape.py` | 44 | **(V1.2, adattato nella V1.3)** icona per l'orizzontale: dimensioni, posizione, nome, tastiera, contrasto, nessuna sovrapposizione; un tocco apre prima la domanda e la risposta porta a vista fissa + schermo intero + blocco; ritorno; come Impostazioni › *Orizzontale fisso*; Invio/Spazio da tastiera; domanda in inglese |
| `ui_test_lang.py` | 186 (183 fino alla V1.3.3: tre controlli sul nome nella V1.4) | **(V1.2)** lingua: si parte in italiano; scelta e persistenza; inglese completo in ogni scheda e stato (nessuna parola italiana, nessun testo senza traduzione); numeri; ritorno all'italiano identico; ripristino e copia di sicurezza; installazione; sensori; schermi stretti e vista orizzontale; **(V1.4)** il nome: intestazione «CIUCHINO LEVEL» e titolo della pagina «Donkey Level» in italiano, «DONKEY LEVEL», «Donkey Level · version…» e «Donkey Level» in inglese |
| `ui_test_v13.py` | 112 | **(V1.3)** la domanda sul lato di rotazione (finestra, ruoli, pulsanti, tastiera, fuoco, `inert`, schede che non ricevono tocchi); «A sinistra»/«A destra» → Sinistra/Destra salvato; ritorno a Cabina con «Verticale» e «Torna a verticale» (anche partendo da Retro); Annulla, Esc, tocco fuori, doppio tocco; da Impostazioni; con il sensore esterno nessuna domanda; riavvio in orizzontale;
  la finestra a 320, 360 e 412 px, chiaro e scuro, contrasti, telefono ruotato con la domanda aperta; la pagina sotto non scorre (tocchi veri); tolleranza: predefinita 0,7° (e prova con 0,65°), valore mostrato ma non salvato, ritardo, Salva, Non salvare, Esc, tocco fuori, più spostamenti una domanda sola, ritorno al valore, cambio scheda, frecce da tastiera, ripristino, tocco vero sul cursore, inglese, tema scuro; dati vecchi e nuovi con 0,6° e copie di sicurezza |
| `ui_test_share.py` | 100 | **(V1.3.1, adattato nella V1.3.2)** la condivisione: dalla V1.3.2 il pulsante è «Dillo ad un amico!» nella riga delle scelte, che si apre prima; menu «Condividi» finto: una richiesta per tocco con il link giusto e il titolo, mai altri dati, anche da tastiera; menu chiuso senza scegliere (nessun messaggio, niente copiato); menu rifiutato o già aperto → copia e «Link copiato.»; senza menu → copia; senza appunti → «Copia questo link: …»; il messaggio sparisce al tocco dopo; dati salvati invariati; inglese; 320, 360 e 412 px, chiaro e scuro (link lungo che va a capo, contrasto ≥ 4,5:1, riga della versione non coperta dalla barra delle schede); «Ripristina» che funziona come prima |
| `ui_test_support.py` | 146 | **(V1.3.2)** «Ti piace Ciuchino Level?» e le due scelte: posto del pulsante (la scheda ha solo tre elementi in più della V1.3); stato di partenza (scelte chiuse, nascoste, fuori dalla tastiera, nessuna richiesta verso l'esterno); apertura e richiusura (`aria-expanded`, cinque e sei tocchi, niente salvato, la riga sopra la barra delle schede, la pagina che scorre da sola quando il pulsante è appena sopra la barra); «Dona con PayPal» a sinistra e «Dillo ad un amico!» a destra, stessa larghezza e altezza, spazi di 10 e 14 px; il messaggio che sparisce; tastiera (Invio, ordine del Tab); il link PayPal lettera per lettera e a pezzi (beneficiario, `no_recurring`, titolo, valuta, nessuna «)» in fondo; **dalla V1.3.3 il link atteso è quello nuovo, senza l'emoji; alla consegna il test non era stato rilanciato, alla chiusura stabile sì: passa tutto**), `target` e `rel`; un tocco apre una scheda nuova con quell'indirizzo, che è l'unica richiesta verso l'esterno (**PayPal intercettato e sostituito: mai contattato**), senza accesso all'app (`window.opener` nullo), app invariata; «Dillo ad un amico!» non apre schede; inglese e cambio di lingua con la riga aperta; 320, 360 e 412 px, chiaro e scuro, italiano e inglese (testi interi, contrasto ≥ 4,5:1, mai oltre due righe); telefono in orizzontale; «Ripristina» come prima |
| `ui_test_ios.py` | 31 (due controlli rafforzati alla chiusura stabile, stesso numero: §10, n. 34) | **(V1.3.3)** il popup dell'asino (circa 20 secondi): Pixel finto → nessun popup, nessuna immagine caricata, le schede si usano; Mac e Windows → nessun popup; iPhone finto (390×664) → l'immagine si carica, sta tutta nello schermo e al centro, velo semitrasparente, l'app è `inert` e `aria-hidden`, la barra delle schede e il disegno sono coperti, i tocchi sulle schede non fanno niente, Esc, Tab e il tocco sullo sfondo non lo chiudono, un tocco sull'asino fa il raglio (4,075 s), un secondo tocco e Invio ne fanno altri, nessun errore in console, ricaricando ricompare, niente salvato; iPhone in orizzontale (844×390) e a 320×568 → sta nello schermo; nome del pulsante in italiano e in inglese; iPad come Mac con tocco (larghezza al massimo 560 px, al centro) e iPad vecchio; `#iphone` su Android lo mostra e il raglio funziona, `#altro` non fa niente |

**Prove della V1.4 (il nome «Donkey Level»), a parte.** `tools/verify-rename.mjs`, `tests/ui/upgrade_from_1_3_3.py` e `tests/ui/layout_rename_check.py` non fanno parte di `run-ui.py` né dei 1.639 controlli: mettono a confronto la V1.4 con la V1.3.3 e quindi servono **solo per questo passaggio**; per una versione nuova vanno adattati o tolti (§13, n. 5).
* `node tools/verify-rename.mjs CARTELLA_release_della_V1.3.3` — la V1.3.3 più le dodici sostituzioni dichiarate (8 + 2 + 2) deve dare la V1.4 **identica, byte per byte**, e le quattro icone devono essere identiche. Esito: «La V1.4 differisce dalla V1.3.3 solo per le sostituzioni dichiarate.»
* `python3 tests/ui/upgrade_from_1_3_3.py CARTELLA_release_della_V1.3.3` (**24 controlli**, circa 22 secondi) — su un sito locale con service worker vero: si apre la V1.3.3, si salvano un piano e delle impostazioni, si mettono al suo posto i file della V1.4 e si riapre. Esito: la vecchia memoria è sparita e resta `donkey-level-v1.4`; il testo salvato è identico a prima; piano e impostazioni ci sono; l'app dice «Ciuchino Level» e «versione 1.4»; titolo della pagina e manifest «Donkey Level»; senza rete l'app si apre; una copia di sicurezza della V1.3.3 si ripristina nella V1.4.
* `python3 tests/ui/layout_rename_check.py` (**58 controlli**, circa 45 secondi) — intestazione e pulsante «Ti piace…?» a 320, 360, 390, 412 e 448 px in italiano e in inglese, e in orizzontale con tutti gli 11 testi del segnalino: mai più alti della V1.3.3, titolo su una riga, niente fuori schermo, nessuno scorrimento orizzontale.
**Sulla V1.4 non sono stati rifatti** (come dice il n. 38 di §10): `ui_test_ext`, `ui_test_bray`, `ui_test_neon`, `ui_test_golandscape`, `ui_test_v13` (349 controlli in tutto) e `python3 tests/ui/mutate-ios.py` (20 rotture). Registri, orari e ambiente: `docs/verifiche/2026-12-06_V1.4.md`.

**Ricostruzione:** `node tools/build.mjs --check` → i 7 file ricostruiti dai sorgenti coincidono, byte per byte, con `release/`.

**Prova «in una cartella pulita» (chiusura stabile):** lo ZIP del progetto è stato estratto in una cartella nuova e lì sono stati rilanciati `verify-release`, `build --check`, `run-all`, `mutation-check` e **tutta** la serie nel browser (1.636 controlli). I file di codice, di test e di strumenti dell'estrazione sono identici (per impronte) a quelli del pacchetto finale: dopo la prova sono stati aggiornati solo i documenti che riportano questi esiti (§10, n. 34). Dettagli, orari e ambiente: `docs/verifiche/2026-12-05_V1.3.3-stabile.md`. **Per la V1.4** lo stesso è stato fatto con lo ZIP provvisorio (codice definitivo, documenti ancora da scrivere): impronte, ricostruzione, icone, sintassi, `run-all`, `mutation-check`, `verify-rename`, aggiornamento e intestazione, tutto superato; **non** la serie nel browser (non rifatta). I file di codice dello ZIP finale devono coincidere, per impronte, con quelli dell'estrazione provvisoria: è stato controllato dopo la confezione, e l'esito sta nel messaggio di consegna (questo documento è dentro lo ZIP e non può riportarlo). Dettagli: `docs/verifiche/2026-12-06_V1.4.md`.

**Studio statistico (non è un test):** `node tools/study-advice.mjs` → percentuali di consigli «corti»/fuori tolleranza su terreni casuali simulati (§10, n. 6).

**Limite di tutte queste prove:** sono simulazioni su un computer. **Non** sostituiscono la prova sul camper (§10.1).

---

## 13. Come modificare il progetto in sicurezza

1. Lavora **solo** in `src/` (il template, `src/pwa/`, `src/assets/`, `src/fonts/`). `release/`, il file ufficiale V1.4 e `archivio/` (V1.0, V1.1, V1.2, V1.3, V1.3.1, V1.3.2 e V1.3.3) non si toccano: una nuova versione ha un nuovo nome (e la precedente va in `archivio/`).
2. `node tools/build.mjs` costruisce in `build/` (cartella ignorata da Git). Prova l'app da lì (https o `localhost`; i sensori e il service worker non funzionano da `file://`).
3. Lancia **tutti** i test: `node tests/run-all.mjs`, `node tests/mutation-check.mjs`, `python3 tests/ui/run-ui.py`. I test leggono `release/index.html`: per provare una versione nuova, copiala dove serve oppure cambia il percorso nei test.
4. Se cambi le **costanti del calcolo**, rifai `node tools/study-advice.mjs` e rileggi §3.6–§3.7 e §10, n. 6.
5. Prima di pubblicare: aggiorna il testo «versione N» nel piè di pagina, il nome `CACHE` in `src/pwa/sw.js` (altrimenti i telefoni restano sulla versione vecchia), `package.json`, `CHANGELOG.md`,
   `SHA256SUMS.txt`, e le descrizioni di questo documento che sono cambiate. Tre test controllano i nomi di versione e di cache: `tests/ui/ui_test_install.py` e `tests/ui/ui_test_v7.py` (piè di pagina; `ui_test_share.py` e `ui_test_support.py` lo controllano in italiano e in inglese) e `tests/ui/pwa_test.py` (cache); `tests/ui/_paths.py` e `tools/verify-release.mjs` il nome del file ufficiale. **(V1.4)** Il piè di pagina comincia con il nome del prodotto («Ciuchino Level · versione N», in inglese «Donkey Level · version N»): cambiando il numero cambia anche la sua voce di `EN` (n. 8), e il nome della cache comincia con `donkey-level-`. Le tre prove della V1.4 (`verify-rename.mjs`, `upgrade_from_1_3_3.py`, `layout_rename_check.py`) confrontano la V1.4 con la V1.3.3: in una cartella nuova vanno adattate o tolte (§12).
   Se aggiungi una pagina di test nuova, registrala in `tests/run-all.mjs` (Node) o `tests/ui/run-ui.py` (browser), e in `tests/mutation-check.mjs` se riguarda il calcolo.
6. **Non** modificare in blocco: una modifica per volta, piccola, con il suo test.
7. **Per aggiungere un modello di cunei** (è quello che ha fatto la V1.1): una riga in `WEDGE_PRESETS` (`src/template.html`) con `id` unico, nome e i **gradini su cui poggia la ruota**, crescenti (non l'altezza totale con il fermo, §4 e §10, n. 17). Il menu e il testo dei gradini si costruiscono da soli. Poi: `test-core.mjs` (numero e ordine dei modelli, quote,
   sezione 13 e 17; se il primo gradino è grande, `testTol` e il controllo del limite, §10, n. 16), `ui_test_v7.py` (`PRE`, elenco del menu, `EXP` con il consiglio atteso a 1,2° e 1,0° scelto lontano dai pareggi, lista «oltre il cuneo»), `tools/study-advice.mjs` per la tabella di §10, n. 6, e la tabella del limite di §10, n. 16.
8. **Per aggiungere o cambiare un testo dell'interfaccia** (V1.2): scrivi il testo **in italiano** dentro `t('…')` (o `M('…')` per i messaggi di stato che restano a lungo, o nell'HTML della pagina) e aggiungi la voce inglese a `EN`, nel gruppo adatto (i gruppi sono commenti dentro `EN`: «Testi fissi della pagina», «Stato della livella», «Piani…», «Impostazioni»…; i testi che in inglese restano uguali vanno in «Nomi uguali in italiano e in inglese»).
   Segnaposto `{nome}` uguali nelle due lingue; apostrofi e virgolette curvi (’ “ ”); nessuna traduzione uguale all'italiano, salvo nomi propri e sigle. Poi `node tests/test-i18n.mjs` dice cosa manca o è in più, e `python3 tests/ui/ui_test_lang.py` guarda la pagina vera in inglese.
   Un testo nuovo scritto dentro un blocco puro (`PARSERS`, `BRAY`, `PWA`) resta in italiano e si traduce all'uscita con `msgText`/`noteText`: aggiungi la voce a `EN` e controlla che il punto d'uscita lo traduca.
9. **Per aggiungere una terza lingua:** una voce in `LANGS`, `LANG_NAME` (col nome nella lingua stessa) e `LOCALE`; un dizionario come `EN` con tutte le 378 voci; far scegliere il dizionario a `t()` e a `translateStatic()` (oggi cercano `EN` quando la lingua non è `it`); `dec()` e le date seguono `LOCALE`.
   `test-i18n.mjs` e `ui_test_lang.py` sono scritti per l'inglese: vanno estesi alla nuova lingua. Il pulsante in Impostazioni si costruisce da `LANGS` (`renderLangUI`).
10. **Per cambiare le soglie del neon:** `NEON_MARGIN` (15 cm) e `NEON_HYST` (2 cm) nel blocco `CORE`; i ritardi della luce (0,3 s e 0,6 s) in `neonUpdate`; i periodi dell'animazione in CSS (`neon-red` 2,4 s, `neon-orange` 5,2 s). Dopo: `test-neon.mjs`, `ui_test_neon.py` (confini a 24/26 cm e tempi) e le mutazioni sul neon in `mutation-check.mjs` nominano questi numeri.
11. **Per cambiare la tolleranza predefinita** (V1.3): `DEFAULTS.tol` nel blocco `SETTINGS`. Se i dati già salvati con il vecchio predefinito devono seguire il nuovo, `OLD_TOL` è il vecchio valore e `migrateTol` lo cambia solo per i dati senza `dv` (o con `dv` più basso di `DATA_VER`): per una **nuova** migrazione alza `DATA_VER` (e scrivila accanto a quella di prima, senza toccare il senso di `dv = 1`).
    Poi aggiorna ciò che nomina il valore: `test-settings.mjs` (`DEFAULTS.tol`, `OLD_TOL`, testo fisso `<output id="fTolOut">` in `src/template.html`), `STATIC_NEUTRAL` in `test-i18n.mjs`, `ui_test_lang.py` («Tilt within ±0.7°…»), `ui_test_v13.py` (valori e prova con 0,65°), `after()` in `ui_test_v7.py`, e le mutazioni in `mutation-check.mjs`.
12. **Per aggiungere una domanda all'utente** (V1.3): chiama `openDialog({ title, text, buttons, cancel, focus })` (§2) con testi in `t('…')` e una voce in `EN` per ognuno; scegli un `cancel` che non cambia niente; un test nel browser con `dlg_answer()` di `tests/ui/uihelp.py` e un controllo in `ui_test_v13.py`
    (o nuovo file registrato in `run-ui.py`). Se la domanda sostituisce un tocco che prima faceva subito qualcosa, **adatta i test che lo facevano** (la V1.3 ha dovuto adattare `ui_test_golandscape`, `ui_test_land` e `ui_test_lang`).
13. **Per cambiare il link di «Dillo ad un amico!»** (V1.3.1, allora «Condividi»): la costante `SHARE_URL`, accanto a `shareApp` in `src/template.html`. Poi cambia anche il valore atteso `LINK` in `tests/ui/ui_test_share.py` (è scritto apposta nel test: con un link diverso nell'app il test deve fallire) e ricostruisci.
    Per cambiare il testo del pulsante: l'HTML (`#shareBtn`) e la voce in `EN` (§13, n. 8); il nome mostrato nel menu «Condividi» è `title` in `shareApp` (dalla V1.4 è `t('Ciuchino Level')`, quindi segue la lingua).
14. **Per cambiare il link della donazione, i testi o la disposizione delle due scelte** (V1.3.2): il link è l'`href` di `#donateBtn` in `src/template.html`, **nell'HTML** (con «&amp;» al posto di «&»), non in JavaScript (§10, n. 30). Poi cambia anche il valore atteso `DONATE` in `tests/ui/ui_test_support.py` (scritto apposta nel test, con «&»: con un link diverso nell'app il test deve fallire) e ricostruisci.
    I testi: l'HTML (`#supportBtn`, `#donateBtn`, `#shareBtn`) e le voci in `EN` (§13, n. 8). La riga delle scelte è `#supportRow` (CSS: griglia a due colonne con 10 px di spazio) e si apre con `toggleSupport`; se una scelta si aggiunge o si toglie, adatta anche `ui_test_support.py` (ordine, larghezze, tastiera) e `ui_test_share.py`.
15. **Per cambiare l'immagine, il riconoscimento o il comportamento del popup dell'asino** (V1.3.3): l'immagine: sostituisci `src/assets/originali/ciuchino-sceglie-android-originale.png` e lancia `python3 tools/make_donkey.py` (Pillow con il WebP), che scrive `src/assets/ciuchino-android.webp` a 720 px di larghezza; se il rapporto fra larghezza e altezza cambia, aggiorna `width` e `height` di `#iosImg`, il `720 / 733` nel CSS di `.iosdonkey` e il controllo delle misure in `test-platform.mjs` (e nello script, che si ferma se le misure non sono 720×733).
    Il riconoscimento: `isAppleMobile` (blocco `PLATFORM`) e la sua tabella in `tests/test-platform.mjs`. Il velo e lo stile: `.iosgate` e `.iosdonkey` nel CSS. Il nome letto dai lettori di schermo: l'`aria-label` di `#iosDonkey`, con la sua voce in `EN`. Per **togliere** l'anteprima basta cancellare `|| location.hash === '#iphone'` in `init()` (e i controlli che la nominano in `ui_test_ios.py`); per togliere del tutto il popup si toglie la riga di `init()` (e il test).
16. **Per cambiare di nuovo il nome dell'app, dentro e fuori** (la V1.4 l'ha fatto con «Donkey Level», §10, n. 38; questa è la lista che si è seguita). Prima chiedere all'utente **quale nome** vuole e **dove**: il nome ha tre posti e due lingue (§11, n. 32). **Prima di tutto misurare che ci stia**: un nome lungo manda a capo il titolo e allunga l'intestazione («Ciuchino Camper Level» lo faceva); `tests/ui/layout_rename_check.py` misura a cinque larghezze. Poi, in `src/template.html` e `src/pwa/`: (a) il `<title>` (non si traduce); (b) il `<h1>`; (c) la riga del piè di pagina, nell'HTML **e** la sua voce `EN`, che contiene anche il numero di versione; (d) il pulsante `#supportBtn` («Ti piace …?», nell'HTML) **e** la sua voce `EN`; (e) il titolo del menu «Condividi» in `shareApp` (`title: t('…')`); (f) la voce `EN` del nome (`'Ciuchino Level': 'Donkey Level'`); (g) `name` e `short_name` di `src/pwa/manifest.webmanifest` (non si traducono) e il commento di `src/pwa/sw.js`; (h) il nome della cache in `sw.js`, come ogni versione.
    Poi i test che quei testi li citano: `ui_test_share.py` (titolo del menu «Condividi»), `ui_test_support.py` (testo del pulsante in italiano e in inglese, che a schermo è maiuscolo: «TI PIACE CIUCHINO LEVEL?» / «LIKE DONKEY LEVEL?»), `ui_test_lang.py` (intestazione e titolo della pagina), `ui_test_install.py`, `pwa_test.py`, `pwa_subpath_test.py`, `test-pwa.mjs` e `test-i18n.mjs` (che conta le voci di `EN`), più le descrizioni in `tests/ui/run-ui.py` e i commenti di `tools/build.mjs`, `tools/make_donkey.py` e `tools/make_icons.py`. **Non** cambiare `camper-in-piano.v1` (chiave del salvataggio) né `camper-in-piano` (campo `app` della copia di sicurezza): sono nomi interni (§0; §11, n. 32) e cambiarli farebbe perdere i dati salvati. Il prefisso del nome della cache invece **si può** cambiare (provato nella V1.4: il service worker cancella ogni memoria con un altro nome). Se cambia l'indirizzo dell'app o del repository: `SHARE_URL` e `LINK` in `ui_test_share.py` (§10, n. 37). Come ogni versione: piè di pagina, cache, `package.json`, `CHANGELOG.md`, `SHA256SUMS.txt`, tutte le prove (§13, n. 5) e la nuova versione in una **cartella nuova** (§11, n. 31). Chi ha già l'app installata vede il nome nuovo sotto l'icona **in ritardo** (§10, n. 38).

---

## 14. Glossario

* **Cuneo**: rampa a gradini su cui si sale con una ruota per alzarla. **Gradino**: una delle altezze fisse del cuneo (1 = la più bassa).
* **Passo**: distanza fra l'asse anteriore e quello posteriore. **Carreggiata**: distanza fra le ruote sinistra e destra (con le gemellate, dal centro della coppia).
* **Beccheggio**: inclinazione davanti/dietro. **Rollio**: inclinazione fra sinistra e destra.
* **Parte alta del telefono verso** (`S.orient`: `front` Cabina · `right` Destra · `rear` Retro · `left` Sinistra): dove punta la parte alta del telefono, appoggiato con lo schermo in su nel camper. Serve solo con il telefono come sensore. La domanda dell'orizzontale la imposta su `left` o `right`; il ritorno in verticale su `front` (V1.3).
* **`dv`** (V1.3): la versione dei dati salvati nel telefono e nella copia di sicurezza (ora 1; i dati delle versioni precedenti non l'hanno). Serve a `migrateTol` per distinguere un 0,6° vecchio da uno scelto a mano.
* **Finestra delle domande** (`openDialog`, V1.3): la finestra al centro con sfondo scurito che chiede «a sinistra o a destra?» e «salvare la tolleranza?».
* **Popup dell'asino** (`#iosGate`, V1.3.3): l'immagine a tutto schermo che su iPhone e iPad ferma l'app («Sorry, I only work with Android!»). **`#iphone`**: scritto in fondo all'indirizzo, lo mostra anche su Android e sul computer (anteprima). **`inert`**: attributo HTML che rende un pezzo di pagina insensibile a tocchi, tastiera e lettori di schermo (usato per l'app sotto il popup e sotto le domande).
* **Piano**: la posizione di «in piano» memorizzata, vista dal telefono nel posto in cui lo si appoggia (§5).
* **Tolleranza**: l'inclinazione massima (per asse) per considerare il camper «in piano»; è anche l'unità di misura del punteggio dei consigli.
* **Rampa continua**: cunei senza gradini (gradino 0): l'altezza si dà al millimetro.
* **Oltre il cuneo** (`over`): serve più altezza del gradino più alto.
* **Donkey Level**: il nome del prodotto e del progetto dal 2026-12-06 (V1.4). Dentro l'app, con la lingua italiana, si legge **Ciuchino Level** (il soprannome dato dall'utente, un asinello con una livella); con l'inglese **Donkey Level**; dove il nome non si traduce (nome dell'app installata, titolo della pagina) **Donkey Level**. **Ciuchino Camper Level**: il nome del progetto il 2026-12-05/06, mai dentro l'app (superato dalla V1.4). **Camper in Piano**: il nome che l'app mostrava sul telefono fino alla V1.3.3; `camper-in-piano` resta, come nome interno, nelle chiavi dei dati e non si rinomina.
* **Versione stabile**: una versione chiusa e protetta: il file ufficiale, `release/` e i sorgenti dell'app non si modificano più (le impronte di `SHA256SUMS.txt`: 32 nella V1.4, 25 file congelati e 7 versioni archiviate); la **V1.3.3** lo è dal 2026-12-05 e le sue prove sono state rifatte tutte. La **V1.4** è chiusa e protetta allo stesso modo ma **non è dichiarata stabile**: le prove non sono state rifatte tutte (§10, n. 38). Ogni cambiamento è una nuova versione in una cartella nuova.
* **Neon** (V1.2): la luce rossa o arancione dietro il camper (§3.9). **Rosso** = non è possibile metterlo in piano con i cunei scelti (serve più del gradino più alto + 15 cm): l'app dice «Non è possibile mettere in piano». **Arancione** = si può migliorare con i cunei: l'app dice quante ruote alzare e di quanto. **Spento** = in piano.
* **Margine del neon** (`NEON_MARGIN`): i 15 cm oltre il gradino più alto che separano l'arancione dal rosso. **Isteresi del neon** (`NEON_HYST`): i 2 cm di differenza fra salire a rosso e tornare ad arancione.
* **Dizionario `EN`**: l'elenco «testo italiano → testo inglese» del blocco `I18N`. **Chiave**: il testo italiano scritto in `t('…')`.
* **PWA**: pagina web che si installa come un'app e funziona anche senza rete.
* **IMU**: sensore inerziale (accelerometro, giroscopio…). In questa app se ne usa solo l'accelerometro.
* **BLE**: Bluetooth a basso consumo (Web Bluetooth in Chrome). **Web Serial**: porta seriale/USB da una pagina web (Chrome).

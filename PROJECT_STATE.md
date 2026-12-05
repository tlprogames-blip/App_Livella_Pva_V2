# Ciuchino Level — Stato del progetto (versione 1.2)

> **Documento di passaggio.** Descrive il progetto com'è nella V1.2 (2026-12-05): la V1.1 (2026-12-04: la V1.0 con due modelli di cunei in più) più **tre novità**: il **neon** rosso/arancione con la regola
> «non è possibile mettere in piano», l'**icona per lo schermo intero in orizzontale** e la **scelta della lingua** (italiano / inglese).
> Quanto è scritto qui della V1.0 e della V1.1 vale anche per la V1.2, salvo dove è indicato: per la V1.1 §0, §3.8, §4, §10 n. 10, 11, 16 e 17, §11 n. 17; per la V1.2 §0, §1, §2, §3.9, §8, §9, §10 n. 1, 11, 13 e 18–21,
> §11 n. 15 e 18–23, §12, §13, §14. Lo scopo è che chiunque (una persona o un'altra intelligenza artificiale) possa capire il progetto e continuarlo **senza la chat in cui è nato**.
> Dove qualcosa non funziona o non è stato verificato, lo dice senza averlo corretto: la V1.0, la V1.1 e la V1.2 *documentano*, non riparano (vedi §10).
> Il codice è in `src/template.html`; i nomi di funzioni e costanti citati qui sono quelli veri e si trovano con una ricerca.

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
| Nome del progetto | **Ciuchino Level**: il soprannome dato dall'utente (un asinello con una livella, che è anche l'icona dell'app) |
| Nome dentro l'app | **Camper in Piano** (titolo della pagina, manifest, scheda del browser); nome breve «In Piano». Sono la stessa app |
| Versione ufficiale | **V1.2** (2026-12-05) = la V1.1 + **neon rosso/arancione** con la regola «non è possibile mettere in piano», **icona per lo schermo intero in orizzontale** e **scelta della lingua** (italiano/inglese). Nel blocco `CORE` si aggiungono solo `NEON_MARGIN`, `NEON_HYST`, `neonNeed` e `neonKind`: `computeLifts` e tutto il calcolo dei consigli sono identici a quelli della V1.1. I blocchi `PARSERS`, `BRAY` e `PWA` sono identici, byte per byte. Nasce un blocco puro in più, `I18N` (il dizionario inglese) |
| La V1.1 | È la V1.0 con due modelli di cunei in più (Fiamma Level Up Jumbo e Premium), del 2026-12-04. Il suo file ufficiale è conservato **intatto** in `archivio/CiuchinoLevel_V1.1.html` (338.119 byte, SHA-256 `160a98e0a3151bbb18c588c4c2fa5b7f174c288c5ae4ea56373d2707fd04d3cd`); dice «versione 1.1» nel piè di pagina |
| La V1.0 | È la «build interna 7» congelata il 2026-12-01, per la quale non era stata cambiata nemmeno una riga dell'app. Il suo file ufficiale è conservato **intatto** in `archivio/CiuchinoLevel_V1.0.html` (337.656 byte, SHA-256 `e4a70f3f2405ddfdd3b55d24a7035ef2fe3ac9993396b9b7653f3c981977e3a1`); dice ancora «versione 7» nel piè di pagina |
| Etichette di versione | Il piè di pagina dell'app dice «Camper in Piano · versione 1.2» e la cache del service worker si chiama `camper-in-piano-v1.2` (V1.1: «1.1» e `camper-in-piano-v1.1`; V1.0: «7» e `camper-in-piano-v7`, §10, n. 11) |
| **File ufficiale** | **`CiuchinoLevel_V1.2.html`** (390.619 byte, SHA-256 `1d52af6649dd23a3ff3f2ef0aa4a4299d2f51e937009a293b8fdeef1c995fd59`) |
| Pacchetto da pubblicare | `release/` (7 file; `release/index.html` è identico, byte per byte, al file ufficiale) |
| Piattaforma di riferimento | Chrome su Android (Pixel 9 Pro XL dell'utente), con la pagina servita da **https** |
| Lingua | L'interfaccia è in **italiano** (di partenza) e in **inglese** (a scelta in Impostazioni, §2 «Lingua»); commenti nel codice e documenti sono in **italiano** |
| Nomi interni da NON rinominare | `camper-in-piano.v1` (chiave del salvataggio nel telefono) e `camper-in-piano` (campo `app` della copia di sicurezza): cambiarli fa «perdere» i piani già salvati sul telefono dell'utente. Il nome della **cache** (`camper-in-piano-v1.2`) invece si cambia a ogni versione, di proposito: al primo avvio il service worker cancella le memorie con un altro nome (la vecchia `camper-in-piano-v1.1`) e scarica l'app nuova; i dati dell'utente (`localStorage`) non si toccano |
| Cronologia | `CHANGELOG.md` (V1.2, V1.1, V1.0 e la storia precedente, ricostruita) |

Come si controlla che nulla sia cambiato: `node tools/verify-release.mjs` (ricalcola gli SHA-256 e li confronta con `SHA256SUMS.txt`) e
`node tools/build.mjs --check` (ricostruisce l'app dai sorgenti e la confronta, byte per byte, con `release/`).

---

## 1. Obiettivo e funzionamento dell'app

**Problema.** Un camper parcheggiato su un terreno non in piano va messo in piano salendo con una o più ruote su dei **cunei**
(rampe a gradini, tipo Fiamma Level Up, Thule Levelers, Milenco Quattro 3). Servono due risposte: *quali ruote* salgono sui cunei
e *a che altezza*, senza tentativi a vuoto. L'app usa il telefono (o un sensore IMU esterno) come inclinometro e le calcola.

**Come si usa** (flusso reale):

1. *Una tantum*, in **Impostazioni**: la **lingua** (italiano o inglese; si parte sempre in italiano), passo e carreggiata del camper (predefiniti 330 e 170 cm), modello dei cunei (o gradino e altezza
   massima a mano), quanti cunei si hanno (**2 o 3**), tolleranza (predefinita ±0,6°), sorgente delle misure (telefono, Bluetooth, USB) e,
   per il telefono, **come è rivolta la sua parte alta** (cabina / destra / retro / sinistra).
2. *Una tantum per ogni posto in cui si appoggia il telefono*, in **Piani**: con il camper già in piano (controllato con una livella a
   bolla) si tocca «Memorizza piano»: 3 secondi di attesa, 2 di misura. Nasce un *piano* (§5).
3. *Ogni volta che si parcheggia*, in **Livella**: l'app mostra beccheggio e rollio, una bolla, e un banner:
   «**Solleva N ruote**» con, per ogni ruota, i centimetri e il gradino del cuneo («7,0 cm · 2 gradini»), oppure «**Basta un cuneo**: ruota X»,
   oppure «**In piano**». Si sale sui cunei, l'app rilegge e aggiorna. Quando entrambi gli assi sono entro la tolleranza il banner diventa verde.
   **Se i cunei scelti non bastano** (sotto la ruota più bassa serve più del loro gradino più alto **+ 15 cm**) il banner diventa **rosso** e dice «**Non è possibile mettere in piano**»: né ruote né centimetri (§3.9).
   Dietro il disegno del camper si accende il **neon**: rosso e lento se non è possibile, arancione e molto lento se si può migliorare con i cunei, spento in piano.
4. Facoltativi: bip e vibrazione che accelerano avvicinandosi al piano; **raglio dell'asinello** dopo 4 secondi di bolla verde costante;
   schermo sempre acceso; vista **orizzontale a schermo fisso** per un monitor in cast (da Impostazioni o con l'**icona** in alto a destra del disegno); installazione come app (PWA) e uso senza rete.

**Schede dell'app:** *Livella* (bolla, ruote, elenco dei cunei), *Piani* (memorizzare, scegliere, rinominare, eliminare, copia di sicurezza),
*Impostazioni* (lingua, visualizzazione, installa come app, il tuo camper, cunei, sensore, uso, raglio, simulazione, diagnostica, ripristino).

**Valori predefiniti** (`DEFAULTS`, `EXT_DEFAULTS` nel codice): passo 330 cm · carreggiata 170 cm · modello cunei «personalizzato» con
gradino 2,5 cm e altezza massima 10 cm · 3 cunei · tolleranza 0,6° · bip off · raglio off · schermo acceso on · vista verticale · lingua italiana (`lang: 'it'`) ·
sensore esterno: profilo «testo», 115200 baud, asse X verso «avanti», asse Z verso «su», unità automatica.

---

## 2. Architettura del software

**Un solo file HTML**, nessuna libreria, nessuna rete in funzione. Tutto sta in `src/template.html` (circa 2.950 righe): CSS in `<style>`,
HTML delle tre schede, e **un solo `<script>`** che contiene una funzione che si esegue subito (IIFE, `'use strict'`).

**Costruzione (`tools/build.mjs`).** Il template contiene tre segnaposto che la build sostituisce:

| Segnaposto | Sostituito con |
|---|---|
| `/*__FONTS__*/` | i tre caratteri (Barlow 400 e 600, Barlow Condensed 700, solo latino) in base64 dentro `@font-face` |
| `<!--__ICON__-->` | la favicon 64 px in base64 e il collegamento `apple-touch-icon` a `icon-maskable-512.png` |
| `__BRAY_B64__` | il file mp3 del raglio in base64 |

L'output (`build/`, o `release/` quando si pubblica) è: `index.html` (autosufficiente), `sw.js`, `manifest.webmanifest`, 4 icone PNG.
La build è **riproducibile**: dagli stessi sorgenti esce lo stesso file, byte per byte.

**Blocchi di logica pura, delimitati da marcatori.** I test Node li estraggono dal file finito con un'espressione regolare e li eseguono
con `new Function`, senza browser. Per questo non devono toccare il DOM:

| Marcatori | Contenuto |
|---|---|
| `// ==== CORE START/END ====` | assi, mappatura sensore→camper, piano memorizzato, angoli, modelli di cunei, `computeLifts`, `windowStats`, e dalla V1.2 il neon (`NEON_MARGIN`, `NEON_HYST`, `neonNeed`, `neonKind`) |
| `// ==== PARSERS START/END ====` | lettura dei byte dei sensori esterni: testo, WitMotion, personalizzato |
| `// ==== I18N START/END ====` | **(V1.2)** il dizionario inglese `EN`: un oggetto «testo italiano → testo inglese» (364 voci). Nessun accesso al DOM |
| `// ==== BRAY START/END ====` | `makeBrayTimer`: il conteggio dei 4 secondi (senza audio) |
| `// ==== PWA START/END ====` | `pwaReadManifest`: legge il manifest e dice cosa non va per l'installazione |

**Ordine del codice** (righe approssimative di `src/template.html`):

| Righe | Sezione |
|---|---|
| 272–312 | CSS del neon (`#neon`, `@keyframes neon-red` e `neon-orange`) |
| 621–882 | CORE (matematica); in coda `NEON_MARGIN`, `neonNeed`, `neonKind` |
| 884–997 | PARSERS |
| 999–1405 | Lingua: `LANGS`, `LANG_NAME`, `LOCALE`, il dizionario `EN` (blocco I18N, 1006–1383), `t`, `M`, `msgText`, `noteText`, `setLocale`, `dec` |
| 1407–1537 | utilità, costanti delle sorgenti e dei profili, `DEFAULTS`, salvataggio (`load`, `save`, `sanitize*`) |
| 1538–1855 | ingresso delle misure (`pushSample`), sensori del telefono, simulazione, diagnosi «nessun dato»; sensori esterni: Bluetooth (`ble*`), USB (`serial*`), scelta della sorgente |
| 1856–2141 | interfaccia di orientamento, sorgente, elenco dei piani; memorizzare un piano (`capturePlane`); copia di sicurezza; impostazioni (`bindNum`, `renderWedgeUI`, `initSettings`) |
| 2142–2221 | BRAY e PWA (blocchi puri) |
| 2222–2437 | pannello «Installa come app» (`appRunChecks`, `appRender`, `initApp`); schermo acceso, bip, raglio (audio) |
| 2438–2692 | disegno: neon (`setNeon`, `neonUpdate`), `miniCar`, `renderLifts`, `setBanner`, `renderCore` (il cuore dell'interfaccia), `render`, `updateDiag` |
| 2693–2792 | vista orizzontale a schermo fisso |
| 2793–2845 | cambio lingua: `registerStatic`, `translateStatic`, `renderLangUI`, `applyLang`, `setLang` |
| 2846–2952 | `init()`: collega tutto e avvia il ciclo di disegno |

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

**Stato.** `S` = `{ settings, planes, planeId, orient, src, ext }` è l'unica parte salvata (`localStorage`, chiave `camper-in-piano.v1`).
Tutto il resto (`buf`, `sensor`, `sim`, `ext`, `perm`…) è temporaneo. Ogni dato letto dal salvataggio o importato passa da
`sanitizeSettings`, `sanitizePlane`, `sanitizeExt`, che riportano i valori ai limiti ammessi (passo 150–700 cm, carreggiata 100–300,
gradino 0–15, altezza massima 1–40, tolleranza 0,2–2°, lingua `it` o `en`…). Impostazioni vecchie: `wedges = 4` (build 6) vale 3.
**Copia di sicurezza**: testo JSON `{ app:'camper-in-piano', v:2, settings, planes, ext }` da copiare/incollare nell'app.

**Ciclo di disegno.** `requestAnimationFrame` chiama `render()` al massimo ogni 90 ms (≈11 volte al secondo). Gli elementi si aggiornano
solo se il testo cambia (`setText`) e l'elenco dei cunei solo se cambia la sua «firma» (`liftSig`).

**Neon (V1.2).** Un'immagine SVG, `#neon`, sta dietro il disegno del camper (stessa cella della griglia: non occupa spazio, `pointer-events: none`, `z-index: -1`). Viene disegnata una sola volta: un alone di luce radiale che illumina lo sfondo, due aloni sfumati (sfocatura 13 e 4,5), un tubo e un'anima chiara
che seguono il contorno del camper (cabina, corpo e quattro ruote in un solo percorso, `#nShape`); dell'animazione CSS cambia solo l'**opacità** (`neon-red` 2,4 s, `neon-orange` 5,2 s), quindi costa quasi nulla. `renderCore` calcola `neonKind(...)` a ogni disegno; `neonUpdate` decide quando cambiare la luce (§8) e `setNeon` la accende,
la cambia o la spegne con una dissolvenza di 0,6 s (`Element.animate`, che parte dall'opacità di quel momento). Il disegno del camper (`#rig`) ha `data-state` = `level` / `lift` / `stop`; con `stop` le quattro ruote restano senza numeri.
Con «riduci movimento» attivo nel telefono (`prefers-reduced-motion`) l'animazione non parte e la luce resta fissa. Nella vista orizzontale lo stesso livello copre tutto il palco.

**Icona dello schermo intero in orizzontale (V1.2).** `#goLandBtn`, in alto a destra del disegno (`.fig`), 44 × 44 px, nascosto con `html[data-view="land"]`; il suo ascoltatore chiama `setView('land', true)`, la stessa funzione di Impostazioni › Visualizzazione › *Orizzontale fisso*
(vista fissa, schermo intero, blocco in orizzontale, se il browser li concede).

**Lingua (V1.2).** Il testo **italiano è la chiave**: `t('Solleva {n} ruote', { n: 2 })` restituisce, in italiano, la stessa stringa (con i `{segnaposto}` riempiti); in inglese cerca la chiave in `EN` e, se manca, restituisce l'italiano e la annota in `window.__i18nMiss` (la leggono i test).
`M(chiave, parametri)` crea un messaggio da conservare e tradurre dopo (`msgText` lo traduce al momento di mostrarlo): serve per i messaggi di stato che restano a lungo (errori del Bluetooth, della porta USB). I blocchi `PARSERS`, `BRAY` e `PWA` restano in italiano, byte per byte come nella V1.1:
le loro note arrivano all'interfaccia e `noteText` le traduce. La pagina HTML fissa si traduce con `registerStatic()` (ricorda i testi originali di ogni nodo di testo e degli attributi `aria-label`, `placeholder` e `title`) e `translateStatic()` (li sostituisce o li ripristina).
`setLang(l)` salva `settings.lang`, aggiorna `<html lang>`, ricostruisce le liste disegnate dal codice e ridisegna: senza ricaricare la pagina. I numeri usano `dec()` (virgola in italiano, punto in inglese) e `LOCALE` per date e ore (`it-IT`, `en-GB`).
Si parte **sempre in italiano**: non si legge `navigator.language`. «Ripristina impostazioni» e il ripristino di una copia di sicurezza non toccano la lingua (come già la vista).

**PWA.** `manifest.webmanifest`: `display: standalone`, `start_url`/`scope` `./`, `orientation: any`, colori `#EDF1EC`/`#16221C`, quattro icone
(«any» e «maskable», 192 e 512). `sw.js`: all'installazione mette in cache `./`, `./index.html`, `./manifest.webmanifest` (il resto, icone comprese, alla
prima richiesta); poi risponde dalla cache e intanto scarica la versione nuova per la volta dopo (*stale-while-revalidate*); ignora le
richieste ad altri siti. Si registra solo se la pagina è servita da `http(s)`. I percorsi sono tutti **relativi**, per funzionare anche in una sottocartella
(GitHub Pages di tipo «progetto»). Per forzare l'aggiornamento su tutti i telefoni si cambia il nome `CACHE` in `sw.js`.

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

Passo 330, carreggiata 170, tolleranza 0,6° (`computeLifts`, nessuna memoria):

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
- [x] Tolleranza regolabile 0,2–2° (cursore a passi di 0,1°); isteresi del verde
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
- [x] **Scelta della lingua** in Impostazioni (V1.2): italiano (predefinito) o inglese, tutta l'app tradotta, numeri e date secondo la lingua, scelta che resta alla riapertura e non cambia con «Ripristina» o con la copia di sicurezza

**Installazione**
- [x] PWA installabile da Chrome (manifest, icone «any» e «maskable», service worker con uso senza rete), funziona anche in una sottocartella
- [x] Pannello «Installa come app» che controlla manifest, icone, service worker e modalità di visualizzazione e dice cosa non va; pulsante «Installa l'app»

---

## 10. Problemi conosciuti e aspetti ancora da verificare

> Nessuno di questi punti è stato corretto nella V1.0, nella V1.1 né nella V1.2: sono **documentati**, come richiesto. Sono in ordine di importanza pratica (i punti 16 e 17 sono nuovi della V1.1, i punti da 18 a 21 della V1.2).

1. **Mai provata sul camper con inclinazioni reali.** Tutti i test della V1.0 e della V1.1 sono su Chrome del computer, con sensori simulati e dispositivi finti. L'utente ha usato le prime versioni sul Pixel 9 Pro XL
   (sensori del telefono, installazione come app) e le ha giudicate buone; le modifiche delle build 6 e 7 (modelli di cunei, 2 o 3 cunei, un cuneo solo, arrotondamento) i due modelli della V1.1 e le tre novità della V1.2 (neon, icona, inglese) sono provati **solo con test e simulazioni**.
   Resta da fare una prova vera (§10.1 più sotto).
2. **WitMotion WT9011DCL (e famiglia):** il parser deriva dalla documentazione del costruttore, **non è mai stato provato con un sensore vero**. Il nome del profilo dice «WT901BLE / BWT901»; il modello che l'utente ha scelto per la prova è il WT9011DCL:
   UUID, formato dei pacchetti e frequenza vanno confermati con il sensore in mano. Se non funziona, la diagnostica mostra i byte ricevuti e il profilo «Bluetooth personalizzato» è la via di riserva.
   Il fondoscala ±16 g è una **ipotesi** (valore di fabbrica): se il sensore è configurato diversamente il modulo non torna e le misure vengono scartate (lo dice il messaggio «modulo … invece di circa 9,8»).
3. **USB su Android:** il messaggio dice che serve «Chrome 148 o più recente» per Web Serial. È un'**affermazione non verificata**; la porta USB non è mai stata provata su un telefono vero.
4. **iPhone/Safari non supportati e non provati.** Safari non ha Web Bluetooth né Web Serial; il codice per i permessi di movimento e l'inversione del segno su iOS c'è ma non è mai stato eseguito su un iPhone.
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
11. **Etichette di versione:** nella V1.0 piè di pagina e cache dicevano «7», non «1.0»; dalla V1.1 dicono «versione 1.1» e `camper-in-piano-v1.1`, dalla V1.2 «versione 1.2» e `camper-in-piano-v1.2`. Vanno aggiornati insieme a ogni nuova versione (§13, n. 5); i test `pwa_test.py` e `ui_test_install.py` controllano i due nomi.
12. **Audio:** Chrome blocca i suoni finché l'utente non tocca lo schermo: il raglio e i bip possono partire solo dopo un tocco (l'app lo spiega). Il volume è quello multimediale. Non c'è un controllo del volume nell'app.
13. **Test nel browser:** richiedono Python, Playwright e Chrome (circa 14 minuti per l'intera serie). Usano un simulatore con un po' di rumore casuale e **non sono deterministici**: quattro controlli di `ui_test_v7.py` cadono su due punti di confine
    e per questo accettano più di un valore: «rampa continua, una ruota sola bassa» (confine di arrotondamento a 9,5 cm, rumore ±0,003 cm: accettati 9,3–9,7 cm) e i tre controlli dell'inclinazione 1,2°/1,0° con cunei a mano 2,5/10
    («Personalizzato», «3 cunei», «2 cunei»; pareggio fra RL 5,0 e RL 2,5, punto 7a: accettati tutti e due).
    Entrambe le tolleranze sono spiegate nei commenti del test. Se un'esecuzione futura mostra un'altra oscillazione dello stesso tipo, è molto probabile un altro pareggio e non un difetto, ma va controllato con `tools/study-advice.mjs`
    e con il modello fisico del test. I controlli sui due modelli della V1.1 (Jumbo, Premium) non cadono su confini: con 4000 letture rumorose simulate in Node il consiglio non cambia mai, e `ui_test_v7.py` è passato 5 volte di seguito (132/132).
    Gli URL di esempio usati dai test (`tiziano.github.io/camper`) non sono reali.
14. **File dell'utente:** il raglio (`src/assets/raglio_originale.mp3`) e l'immagine dell'icona (`src/assets/originali/ciuchino-level-originale.png`) sono forniti dall'utente: i diritti di uso e di redistribuzione sono suoi.
15. **Nessun controllo di precisione assoluta del sensore:** la qualità dell'accelerometro del telefono (offset, deriva con la temperatura) non è caratterizzata. Il piano memorizzato ne compensa la parte costante.
16. **Tolleranza troppo stretta per il primo gradino del modello: i cunei possono «rimbalzare» senza arrivare mai in piano** (emerso con i modelli della V1.1; vale per ogni modello).
    Un cuneo alto *h* sotto una sola ruota inclina il camper di *h*/2 su entrambi gli assi (§3.4): il primo gradino non può correggere meno di metà della sua altezza, cioè 3,5 cm di beccheggio per il Premium (primo gradino 7 cm).
    La tolleranza del beccheggio in centimetri è passo × sin(tolleranza): 3,456 cm a 0,6° con passo 330. Poiché 3,5 > 3,456, per qualche terreno **nessuna** combinazione di gradini lascia il camper entro la tolleranza: il consiglio migliore
    lascia il beccheggio a ±3,5 cm (±0,608°, cioè 1,01 tolleranze); la memoria del consiglio non si applica (vale solo entro la tolleranza, §3.6); e dopo aver messo i cunei l'app può proporre di spostarli da davanti a dietro e viceversa, senza mai diventare verde.
    Misurato con la prova a ciclo chiuso di `tests/test-core.mjs` (passo 330, carreggiata 170, 2 e 3 cunei, cunei messi tutti insieme o uno alla volta, terreni casuali con seme fisso). Percentuale di terreni che **non arrivano mai in piano**:

    | Modello (primo gradino, cm) | 0,3° | 0,4° | 0,5° | **0,6° (predefinita)** | 0,7° |
    |---|---|---|---|---|---|
    | Fiamma Level Up (4) | 15,4% | 0% | 0% | 0% | 0% |
    | Fiamma Level Up Jumbo (6) | 69,9% | 41,3% | 4,5% | **0%** | 0% |
    | Fiamma Level Up Premium S (4) | 24,9% | 0% | 0% | 0% | 0% |
    | Fiamma Level Up Premium (7) | 80,1% | 62,1% | 33,1% | **1,4%** (22 su 1605) | 0% |
    | Thule Levelers (4,4) | 28,7% | 0% | 0% | 0% | 0% |
    | Milenco Quattro 3 (4) | 21,4% | 0% | 0% | 0% | 0% |

    Il Premium arriva a 0 già da 0,61° (0,62° e 0,65° nei test); il cursore delle Impostazioni va a passi di 0,1°, quindi il primo valore utile è **0,7°**. Il limite c'era già nella V1.0 per tolleranze molto strette (a 0,3° con i quattro modelli di allora)
    ma non era stato misurato né scritto. Con la V1.1 tocca la tolleranza **predefinita** solo il Premium. I cunei manuali non sono stati misurati: vale la stessa regola.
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
20. **L'inglese è stato scritto dall'assistente e non è stato riletto da una persona di madrelingua** (V1.2). 364 voci; scelte di vocabolario: «wedges» per i cunei, «step» per il gradino, «reference» per il piano memorizzato, «Level / References / Settings» per le schede, «Front / Right / Rear / Left» per le direzioni del telefono.
    Il test `test-i18n.mjs` garantisce che ogni testo abbia la sua traduzione, che i segnaposto coincidano e che non resti italiano, **non** che l'inglese sia elegante. Un messaggio nuovo scritto in un blocco puro (`PARSERS`, `BRAY`, `PWA`) o in un testo di errore va aggiunto al dizionario (§13, n. 8).
21. **Con il rosso l'app non dà alcun consiglio** (richiesta dell'utente). Se per un camper reale la soglia di 15 cm fosse troppo bassa (o troppo alta), l'utente vedrebbe «Non è possibile» anche quando qualche cuneo sarebbe servito (o, al contrario, il consiglio «oltre il cuneo» per ruote che non arrivano). Bolla, beccheggio e rollio restano sempre visibili.
    L'avviso «Pendenza forte, oltre 12°» di `renderCore` ora quasi non compare più (a 12° con le impostazioni predefinite servirebbero ~68 cm, e il rosso scatta oltre 25); resta raggiungibile con passo e carreggiata molto piccoli e cunei molto alti.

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
10. **Dati nel telefono (`localStorage`) e copia di sicurezza a testo.** Nessun server, nessun account. Chiavi e formato (`camper-in-piano.v1`, `app: 'camper-in-piano'`, `v: 2`) non vanno rinominati: la V1.0 deve poter leggere i dati delle versioni precedenti.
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
23. **L'icona dell'orizzontale non ha una logica sua:** richiama `setView('land', true)`, la stessa funzione di Impostazioni › *Orizzontale fisso*. Una sola strada verso la vista fissa e lo schermo intero, quindi un solo punto da provare e da correggere.

---

## 12. Test e verifiche

Tutti i test leggono l'app **congelata** in `release/index.html`. Si lanciano dalla cartella principale.

**Test dei calcoli (senza browser, solo Node ≥ 18): `node tests/run-all.mjs` → 289 controlli** (247 nella V1.1, 235 nella V1.0)

| File | Controlli | Che cosa verifica |
|---|---|---|
| `test-core.mjs` | 133 (121 nella V1.0) | rotazione `alignToZ`; mappatura telefono→camper (4 orientamenti × 2 assi a 5°) e sua inversa; angoli; modello fisico indipendente (minimi quadrati) di una e due ruote sollevate; soluzione esatta `R+P`/`|R−P|`; arrotondamento (`liftFor`, `roundUp1`, casi al limite e con rumore 1e-9); tolleranza e «in piano» (8000 casi); mai la ruota alta, mai più dei cunei disponibili; ogni altezza proposta è un gradino vero (4257 casi); confronto con una ricerca a forza bruta su TUTTE le combinazioni; i 6 modelli, i loro nomi, id e altezze (almeno due gradini ciascuno); **sezione 18 (V1.1): Jumbo 1° di beccheggio, 1° di rollio e 3° («oltre»), Premium 3° e 4°, e il confronto fra metà del primo gradino e la tolleranza**; cunei manuali e rampa; 2 e 3 cunei; un cuneo solo (buca sotto una ruota, 200 casi); dosso; oltre il cuneo; memoria del consiglio (rumore ±0,5 mm sul confine: 181 cambi senza memoria, 0 con memoria); anello chiuso: ogni terreno raggiungibile arriva in piano in ≤ 3 letture (15.681 prove), un cuneo alla volta in ≤ 5 |
| `test-ext.mjs` | 43 | i 24 montaggi validi e le 12 coppie di assi non valide; sensore piatto, capovolto, montato di taglio; piano memorizzato con ogni montaggio; normalizzazione degli UUID; lettura del testo (riga spezzata fra notifiche, unità automatiche g/m/s²/mg, colonne saltate, intestazioni, righe lunghissime); WitMotion (pacchetti da 20 e 11 byte, somma di controllo, pacchetti spezzati o doppi, byte spuri, rumore casuale); personalizzato (interi e decimali, little/big endian, offset, notifica corta, NaN) |
| `test-bray.mjs` | 27 | i 4 secondi, il riarmo di 2 s, le pause oltre 1 s, il movimento, l'opzione spenta, audio bloccato (il raglio resta «dovuto»), ingressi casuali (con un orologio finto, senza attese vere) |
| `test-pwa.mjs` | 44 | lettura del manifest e diagnosi (nome, `start_url`, `scope`, `display`, icone 192/512, maskable) |
| `test-neon.mjs` | 24 (nuovo, V1.2) | `neonKind` e `neonNeed`: margine 15 e isteresi 2; in piano → spento anche se prima era rosso; soglie con cunei a mano e con Level Up, Jumbo e Premium; isteresi (da rosso si torna arancione solo sotto soglia − 2 cm); ±9° a passi di 0,3° con soli tre esiti possibili; con il rosso nessuna combinazione di cunei «ci sta» e il confine è esatto per quattro modelli; entro la tolleranza il neon è sempre spento |
| `test-i18n.mjs` | 18 (nuovo, V1.2) | il dizionario inglese: ogni testo italiano del codice, delle tabelle (modelli, orientamenti, ruote, sorgenti…), del manifest e della pagina ha la sua voce; nessuna voce inutilizzata, doppia o vuota; segnaposto `{nome}` uguali nelle due lingue; nessuna traduzione uguale all'italiano (salvo nomi propri) o con parole italiane; apostrofi e virgolette curvi; nessun testo italiano dimenticato fuori da `t()`; lingua predefinita italiano e nessun `navigator.language`; avviso senza JavaScript bilingue; singolare e plurale delle ruote; messaggio del rosso nelle due lingue |

**Controllo «a mutazioni»: `node tests/mutation-check.mjs`.** Rompe di proposito il codice in una copia temporanea (**21 modifiche**) e verifica che almeno un test fallisca; prima prova la copia intatta, che deve passare. Le 13 della V1.0: segno del rollio, asse del beccheggio, orientamento «cabina»,
piano ignorato, arrotondamento per difetto, gradino insufficiente accettato, peso della mancanza azzerato, limite di 2 cunei ignorato, ripartizione rollio/beccheggio, tolleranza ignorata, fondoscala e somma di controllo WitMotion, attesa del raglio. Le 8 della V1.2:
margine del neon di 10 cm invece di 15, nessuna isteresi tra rosso e arancione, neon acceso anche in piano, soglia che ignora l'altezza dei cunei, rosso e arancione scambiati, traduzione mancante, segnaposto sbagliato in una traduzione, traduzione rimasta in italiano.
Nella V1.2: **21 su 21 rilevate** (13 su 13 nella V1.0 e nella V1.1). Non modifica `release/`.

**Test nel browser (Python + Playwright + Chrome): `python3 tests/ui/run-ui.py`** — **1.244 controlli** in 11 file (974 in 8 file nella V1.1; i tre nuovi sono `ui_test_neon`, `ui_test_golandscape` e `ui_test_lang`), circa 14 minuti (hanno un po' di rumore casuale: vedi §10, n. 13).
Aprono l'app con Chrome, muovono sensori finti (telefono simulato, Bluetooth e porta seriale finti) e controllano cosa si vede: schermate principali, vista orizzontale su molte dimensioni di schermo, sensori esterni, raglio, pannello di installazione,
impostazioni dei cunei (`ui_test_v7`), il neon, l'icona e l'inglese (tabella sotto), PWA su un server locale con uso senza rete, PWA in una sottocartella. Salvano schermate in `tests/ui/_out/` (cartella non inclusa nel pacchetto).

| File | Controlli | Che cosa verifica |
|---|---|---|
| `ui_test2.py` | 60 | livella senza sensori, riepilogo dei piani, schermate di base |
| `ui_test_land.py` | 469 | vista orizzontale a schermo fisso su molte misure e negli stati peggiori: niente scorrimento, niente fuori dal palco, niente sovrapposizioni; impostazione, ritorno, invito a ruotare |
| `ui_test_ext.py` | 84 | sensori esterni Bluetooth e USB (finti): pannelli, stati, messaggi, diagnostica |
| `ui_test_bray.py` | 63 | raglio di conferma: file incorporato, tempi, riarmo, opzione |
| `ui_test_install.py` | 119 | pannello «Installa come app»: controlli, avvisi, stati |
| `ui_test_v7.py` | 132 | impostazioni dei cunei, modelli, consigli visti nella pagina, «oltre il cuneo» |
| `pwa_test.py`, `pwa_subpath_test.py` | 20, 27 | PWA su un server locale con uso senza rete; installabilità in una sottocartella (come GitHub Pages) |
| `ui_test_neon.py` | 46 | **(V1.2)** neon rosso/arancione/spento; testi e ruote con il rosso; periodi 2,4 e 5,2 s; nessun tocco intercettato, nessuno spostamento; confini e isteresi; modelli di cunei; «riduci animazioni» |
| `ui_test_golandscape.py` | 41 | **(V1.2)** icona per l'orizzontale: dimensioni, posizione, nome, tastiera, contrasto, nessuna sovrapposizione; un tocco = vista fissa + schermo intero + blocco; ritorno; come Impostazioni › *Orizzontale fisso* |
| `ui_test_lang.py` | 183 | **(V1.2)** lingua: si parte in italiano; scelta e persistenza; inglese completo in ogni scheda e stato (nessuna parola italiana, nessun testo senza traduzione); numeri; ritorno all'italiano identico; ripristino e copia di sicurezza; installazione; sensori; schermi stretti e vista orizzontale |

**Ricostruzione:** `node tools/build.mjs --check` → i 7 file ricostruiti dai sorgenti coincidono, byte per byte, con `release/`.

**Studio statistico (non è un test):** `node tools/study-advice.mjs` → percentuali di consigli «corti»/fuori tolleranza su terreni casuali simulati (§10, n. 6).

**Limite di tutte queste prove:** sono simulazioni su un computer. **Non** sostituiscono la prova sul camper (§10.1).

---

## 13. Come modificare il progetto in sicurezza

1. Lavora **solo** in `src/` (il template, `src/pwa/`, `src/assets/`, `src/fonts/`). `release/`, il file ufficiale V1.2 e `archivio/` (V1.0 e V1.1) non si toccano: una nuova versione ha un nuovo nome (e la precedente va in `archivio/`).
2. `node tools/build.mjs` costruisce in `build/` (cartella ignorata da Git). Prova l'app da lì (https o `localhost`; i sensori e il service worker non funzionano da `file://`).
3. Lancia **tutti** i test: `node tests/run-all.mjs`, `node tests/mutation-check.mjs`, `python3 tests/ui/run-ui.py`. I test leggono `release/index.html`: per provare una versione nuova, copiala dove serve oppure cambia il percorso nei test.
4. Se cambi le **costanti del calcolo**, rifai `node tools/study-advice.mjs` e rileggi §3.6–§3.7 e §10, n. 6.
5. Prima di pubblicare: aggiorna il testo «versione N» nel piè di pagina, il nome `CACHE` in `src/pwa/sw.js` (altrimenti i telefoni restano sulla versione vecchia), `package.json`, `CHANGELOG.md`,
   `SHA256SUMS.txt`, e le descrizioni di questo documento che sono cambiate. Due test controllano i nomi di versione e di cache: `tests/ui/ui_test_install.py` (piè di pagina) e `tests/ui/pwa_test.py` (cache); `tests/ui/_paths.py` e `tools/verify-release.mjs` il nome del file ufficiale.
   Se aggiungi una pagina di test nuova, registrala in `tests/run-all.mjs` (Node) o `tests/ui/run-ui.py` (browser), e in `tests/mutation-check.mjs` se riguarda il calcolo.
6. **Non** modificare in blocco: una modifica per volta, piccola, con il suo test.
7. **Per aggiungere un modello di cunei** (è quello che ha fatto la V1.1): una riga in `WEDGE_PRESETS` (`src/template.html`) con `id` unico, nome e i **gradini su cui poggia la ruota**, crescenti (non l'altezza totale con il fermo, §4 e §10, n. 17). Il menu e il testo dei gradini si costruiscono da soli. Poi: `test-core.mjs` (numero e ordine dei modelli, quote,
   sezione 13 e 17; se il primo gradino è grande, `testTol` e il controllo del limite, §10, n. 16), `ui_test_v7.py` (`PRE`, elenco del menu, `EXP` con il consiglio atteso a 1,2° e 1,0° scelto lontano dai pareggi, lista «oltre il cuneo»), `tools/study-advice.mjs` per la tabella di §10, n. 6, e la tabella del limite di §10, n. 16.
8. **Per aggiungere o cambiare un testo dell'interfaccia** (V1.2): scrivi il testo **in italiano** dentro `t('…')` (o `M('…')` per i messaggi di stato che restano a lungo, o nell'HTML della pagina) e aggiungi la voce inglese a `EN`, nel gruppo adatto (i gruppi sono commenti dentro `EN`: «Testi fissi della pagina», «Stato della livella», «Piani…», «Impostazioni»…; i testi che in inglese restano uguali vanno in «Nomi uguali in italiano e in inglese»).
   Segnaposto `{nome}` uguali nelle due lingue; apostrofi e virgolette curvi (’ “ ”); nessuna traduzione uguale all'italiano, salvo nomi propri e sigle. Poi `node tests/test-i18n.mjs` dice cosa manca o è in più, e `python3 tests/ui/ui_test_lang.py` guarda la pagina vera in inglese.
   Un testo nuovo scritto dentro un blocco puro (`PARSERS`, `BRAY`, `PWA`) resta in italiano e si traduce all'uscita con `msgText`/`noteText`: aggiungi la voce a `EN` e controlla che il punto d'uscita lo traduca.
9. **Per aggiungere una terza lingua:** una voce in `LANGS`, `LANG_NAME` (col nome nella lingua stessa) e `LOCALE`; un dizionario come `EN` con tutte le 364 voci; far scegliere il dizionario a `t()` e a `translateStatic()` (oggi cercano `EN` quando la lingua non è `it`); `dec()` e le date seguono `LOCALE`.
   `test-i18n.mjs` e `ui_test_lang.py` sono scritti per l'inglese: vanno estesi alla nuova lingua. Il pulsante in Impostazioni si costruisce da `LANGS` (`renderLangUI`).
10. **Per cambiare le soglie del neon:** `NEON_MARGIN` (15 cm) e `NEON_HYST` (2 cm) nel blocco `CORE`; i ritardi della luce (0,3 s e 0,6 s) in `neonUpdate`; i periodi dell'animazione in CSS (`neon-red` 2,4 s, `neon-orange` 5,2 s). Dopo: `test-neon.mjs`, `ui_test_neon.py` (confini a 24/26 cm e tempi) e le mutazioni sul neon in `mutation-check.mjs` nominano questi numeri.

---

## 14. Glossario

* **Cuneo**: rampa a gradini su cui si sale con una ruota per alzarla. **Gradino**: una delle altezze fisse del cuneo (1 = la più bassa).
* **Passo**: distanza fra l'asse anteriore e quello posteriore. **Carreggiata**: distanza fra le ruote sinistra e destra (con le gemellate, dal centro della coppia).
* **Beccheggio**: inclinazione davanti/dietro. **Rollio**: inclinazione fra sinistra e destra.
* **Piano**: la posizione di «in piano» memorizzata, vista dal telefono nel posto in cui lo si appoggia (§5).
* **Tolleranza**: l'inclinazione massima (per asse) per considerare il camper «in piano»; è anche l'unità di misura del punteggio dei consigli.
* **Rampa continua**: cunei senza gradini (gradino 0): l'altezza si dà al millimetro.
* **Oltre il cuneo** (`over`): serve più altezza del gradino più alto.
* **Neon** (V1.2): la luce rossa o arancione dietro il camper (§3.9). **Rosso** = non è possibile metterlo in piano con i cunei scelti (serve più del gradino più alto + 15 cm): l'app dice «Non è possibile mettere in piano». **Arancione** = si può migliorare con i cunei: l'app dice quante ruote alzare e di quanto. **Spento** = in piano.
* **Margine del neon** (`NEON_MARGIN`): i 15 cm oltre il gradino più alto che separano l'arancione dal rosso. **Isteresi del neon** (`NEON_HYST`): i 2 cm di differenza fra salire a rosso e tornare ad arancione.
* **Dizionario `EN`**: l'elenco «testo italiano → testo inglese» del blocco `I18N`. **Chiave**: il testo italiano scritto in `t('…')`.
* **PWA**: pagina web che si installa come un'app e funziona anche senza rete.
* **IMU**: sensore inerziale (accelerometro, giroscopio…). In questa app se ne usa solo l'accelerometro.
* **BLE**: Bluetooth a basso consumo (Web Bluetooth in Chrome). **Web Serial**: porta seriale/USB da una pagina web (Chrome).

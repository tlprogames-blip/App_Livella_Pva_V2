# Donkey Level — RIPARTIRE QUI

> **Da aprire per primo in una chat nuova.** Dice che cos'è questo progetto, in che stato è, che cosa leggere, quali controlli lanciare, che cosa **non** toccare e come si fa una versione nuova. In fondo c'è un testo pronto da incollare nella chat.
> Stato al **2026-12-06**: la versione attuale è la **V1.5**, cioè la V1.4 con **l'interruttore del tema chiaro o scuro** in Impostazioni (l'app **parte sempre scura**, anche con il telefono in tema chiaro, e la scelta si salva). Il prodotto e il progetto si chiamano **Donkey Level**; dentro l'app, in italiano, si legge **«Ciuchino Level»** (in inglese «Donkey Level»); l'icona dell'app installata e il titolo della pagina dicono «Donkey Level». **La V1.5 non è dichiarata stabile** (l'utente non l'ha chiesto), ma di lei è stata rifatta **tutta la serie di prove**; l'**ultima versione dichiarata stabile resta la V1.3.3** (§1, §8). Fino alla V1.3.3 l'app sul telefono si chiamava «Camper in Piano».

## 1. Che cos'è, in cinque righe

* Un'**app web (PWA) in un solo file** che fa da livella per camper: legge i sensori del telefono (o di un sensore esterno Bluetooth/USB), mostra bolla, beccheggio e rollio, e dice **su quali ruote mettere i cunei e di quanto**. Salva i piani di riferimento, conferma con il raglio di un asino dopo 4 secondi di bolla verde, ha il neon rosso/arancione, l'italiano e l'inglese, il tema scuro o chiaro a scelta (V1.5) e (V1.3.3) un popup per chi la apre da un iPhone o da un iPad.
* L'utente la usa su un **Pixel 9 Pro XL** (Android). La pubblica da sé su GitHub Pages (indirizzo in `SHARE_URL`, dentro `src/template.html`): i **7 file di `release/`** sono il pacchetto da pubblicare.
* Il progetto è fatto perché **chiunque lo riprenda** (una chat nuova, un'altra persona) trovi tutto qui dentro: sorgenti, strumenti di costruzione, test, documenti, impronte. Non serve nessuna chat precedente.
* **Versione attuale = V1.5, 563.694 byte, SHA-256 `5f232a1828f992886b5beb198b96a42d98a086a0ad34b6eeac814a38745a6919`**, file ufficiale `DonkeyLevel_V1.5.html` (identico a `release/index.html`). È la V1.4 con l'interruttore del tema; i colori dei due temi sono quelli della V1.4 (provato) e i blocchi di calcolo, sensori, raglio, installazione e iPhone/iPad sono identici, byte per byte, a quelli della V1.4. **Chi ha il telefono in tema chiaro vede l'app scura dopo l'aggiornamento**, finché non sceglie «Chiaro». Non è «stabile» perché l'utente non l'ha chiesto; la serie di prove è stata rifatta **tutta** (§5, §7, §8).
* **Versione precedente = V1.4, 560.763 byte, SHA-256 `afa8a48b6cf67ff8b07dfd99e919016d241e8beeb24e3754e7396e2ff97bf967`**, in `archivio/DonkeyLevel_V1.4.html`: la V1.3.3 con i soli nomi cambiati. La sua cartella `release/` (nello ZIP `Donkey-Level-V1.4.zip`, **da conservare**) serve alla prova di aggiornamento (§5).
* **Ultima versione stabile = V1.3.3, 560.461 byte, SHA-256 `d3f5ff261cd2fd31d45388c58be588fd865fc564d2a00cfdb85ea2279a4c7b6e`**, conservata intatta in `archivio/DonkeyLevel_V1.3.3.html`. Il suo progetto completo (con i suoi test e il verbale delle prove) è lo ZIP `Ciuchino-Camper-Level-V1.3.3-STABILE.zip` consegnato alla chiusura stabile: **va conservato**, è il punto di ritorno se la V1.5 desse problemi.
* Le prove automatiche sono **simulazioni su un computer** (Chrome del computer che finge sensori, schermi e telefoni): l'assistente non ha mai provato l'app su un telefono vero, e il popup per iPhone e iPad non è mai stato visto su un iPhone o un iPad veri.

## 2. Le sei cose da sapere prima di toccare qualcosa

1. **La V1.5 non si modifica** (e la V1.4 e la V1.3.3, in `archivio/`, nemmeno). Il file ufficiale, `release/`, `src/template.html`, `src/pwa/`, `src/assets/`, `src/fonts/` e `archivio/` sono fermati dalle 33 impronte di `SHA256SUMS.txt` (`node tools/verify-release.mjs`). **Ogni** cambiamento dell'app, anche solo una parola, è una **versione nuova in una cartella nuova** (§6).
2. **Il nome «Donkey Level» ha tre posti e due lingue.** Dentro l'app si legge nella lingua scelta: **«Ciuchino Level»** in italiano e **«Donkey Level»** in inglese (intestazione, piè di pagina, pulsante «Ti piace…?», titolo del menu «Condividi»). Dove il nome **non si può tradurre** è sempre **«Donkey Level»**: il nome dell'app installata e della sua icona (`manifest.webmanifest`, `name` e `short_name`) e il titolo statico della pagina (`<title>`). Chi aggiunge un testo con il nome nell'app deve fare lo stesso: voce nel dizionario `EN` (`'Ciuchino Level': 'Donkey Level'`). È la regola data dall'utente il 2026-12-06 (`PROJECT_STATE.md` §10, n. 38; §11, n. 32).
3. **Non rinominare i nomi interni:** `camper-in-piano.v1` (chiave del salvataggio nel telefono) e `camper-in-piano` (campo `app` della copia di sicurezza). Cambiarli fa **perdere i dati salvati** a chi usa già l'app e fa rifiutare le copie di sicurezza già fatte (`PROJECT_STATE.md` §10, n. 38). Il nome della **cache** (`donkey-level-v1.5`, in `src/pwa/sw.js`) è un'altra cosa: cambia a ogni versione, e anche il suo prefisso si può cambiare senza danni, perché il service worker cancella da solo ogni cache con un nome diverso dal suo (è provato: `tests/ui/upgrade_from_1_3_3.py`, che sta nella cartella della V1.4).
4. **Il testo italiano è la chiave dell'inglese.** Ogni testo dell'interfaccia scritto in italiano ha la sua voce nel dizionario `EN`; se si cambia uno si cambia l'altro (un test controlla). `PROJECT_STATE.md` §13, n. 8.
5. **Il service worker cambia a ogni versione** (il nome della cache in `src/pwa/sw.js`): senza, i telefoni che l'hanno installata restano sulla versione vecchia.
6. **Il tema è `dark` o `light`, parte sempre scuro e non segue il telefono** (V1.5). Sta in `settings.theme`; lo applicano un piccolo script nella testa della pagina (prima del primo disegno) e `applyTheme()`; ciò che non è esattamente `light` è scuro, e **le due regole devono restare uguali**. Chi scrive un test nel browser che vuole l'app chiara usa `theme_script('light')` (`tests/ui/_paths.py`), **non** `color_scheme`, e **non** scrive nel salvataggio all'avvio: lo ha fatto la prima versione e faceva perdere dati ai test a caso (`PROJECT_STATE.md` §10, n. 39; §11, n. 33; §13, n. 17).

## 3. Che cosa leggere, e in che ordine

| # | File | Perché |
|---|---|---|
| 1 | questo file | lo stato, le regole, i comandi |
| 2 | `README.md` | come si usa l'app, come si pubblica e si aggiorna, i comandi |
| 3 | `PROJECT_STATE.md` | **§0** (tabella di stato), **§10** (problemi noti e interpretazioni; gli ultimi: n. 32–39), **§11** (decisioni; le ultime: n. 28–33), **§13** (come modificare in sicurezza); il resto quando serve: modello matematico, sensori, interfaccia |
| 4 | `CHANGELOG.md` | le voci «1.5», «1.4» e «1.3.3 stabile»: che cosa è successo e perché |
| 5 | `STORICO_VERSIONI.md` | tutte le versioni, con file, impronte e prove |
| 6 | `FILES.md` | a che cosa serve ogni file |
| 7 | `docs/verifiche/2026-12-06_V1.5.md` | gli esiti delle prove della V1.5 (serie completa): comandi, ambiente, orari, la trappola trovata nei test e che cosa **non** è stato provato |
| 8 | `docs/verifiche/2026-12-06_V1.4.md` | gli esiti delle prove della V1.4: che cosa è stato rifatto, che cosa **no** |
| 9 | `docs/verifiche/2026-12-05_V1.3.3-stabile.md` | gli esiti delle prove **complete** della V1.3.3 stabile |

## 4. Come è fatto, in dieci righe

* Un solo file di sorgente, **`src/template.html`** (HTML + CSS + JavaScript, tutto dentro una funzione che si esegue subito, `'use strict'`). `node tools/build.mjs` ci incorpora i tre caratteri (Barlow), la piccola icona, il raglio (mp3) e l'immagine dell'asino (WebP) in base64 e scrive i 7 file di `release/`: `index.html`, `sw.js`, `manifest.webmanifest` e quattro icone.
* I calcoli e i lettori dei sensori stanno in **blocchi puri** del template, tra `// ==== CORE|PARSERS|I18N|SETTINGS|BRAY|PWA|PLATFORM START ====` e `… END ====`. I test Node (`tests/test-*.mjs`) ne estraggono il testo da `release/index.html` e lo eseguono: provano il codice vero, non una copia.
* I test nel browser (`tests/ui/ui_test_*.py`, Python + Playwright + Chromium) aprono `release/index.html`, muovono sensori finti e controllano che cosa si vede. Alcuni misurano i tempi (il raglio dopo 4 secondi): **non lanciare altro sul computer mentre girano** (§5).
* Il controllo «a mutazioni» (`tests/mutation-check.mjs`, `tests/ui/mutate-ios.py`, `tests/ui/mutate-theme.py`) rompe di proposito un punto del codice in una **copia** e vuole che un test se ne accorga: serve a sapere che i test servono davvero. Se una rottura **non** viene rilevata, la lacuna è del test: si aggiunge o si rafforza un controllo, **non** si toglie la rottura (è successo due volte alla chiusura stabile: `PROJECT_STATE.md` §10, n. 34).
* Il dizionario inglese `EN` ha 382 voci (quattro più della V1.4: `Tema`, `Tema dell’app`, `Scuro`, `Chiaro`); il testo italiano è la chiave.
* **Il tema** (V1.5): `:root` è lo scuro, `:root[data-theme="light"]` il chiaro (18 variabili ciascuno, valori della V1.4); la scelta sta in `settings.theme`, la valida `themeOf` (blocco `SETTINGS`) e un piccolo script nella testa della pagina la applica prima del primo disegno; il riquadro «Tema» è in Impostazioni (`PROJECT_STATE.md` §2 «Tema chiaro o scuro»).

## 5. I controlli da lanciare (e che cosa devono dire)

Requisiti: **Node.js 18 o più recente** (nessun pacchetto da installare); per le prove nel browser **Python 3, `pip install playwright` e Chrome o Chromium** (con `CHROME_PATH=…` si indica quale). Si lanciano dalla cartella principale del progetto. Nelle prove della chiusura stabile, della V1.4 e della V1.5: Node v22.23.5, Python 3.13.18, Playwright 1.63.0, Chromium 157.0.8103.78.

| Comando | Che cosa fa | Esito atteso | Durata |
|---|---|---|---|
| `node tools/verify-release.mjs` | ricalcola le impronte e le confronta con `SHA256SUMS.txt` | «Tutti i 33 file congelati coincidono con la versione 1.5.» | pochi secondi |
| `node tools/build.mjs --check` | ricostruisce dai sorgenti e confronta con `release/` | i 7 file coincidono (nessuna riga di errore, uscita 0) | pochi secondi |
| `node tests/run-all.mjs` | test dei calcoli (8 file) | «Tutti i 344 controlli superati.» | pochi secondi |
| `node tests/mutation-check.mjs` | rompe 48 punti del codice, una alla volta, in una copia | «Tutte le 48 mutazioni sono state rilevate dai test.» | circa 1 minuto e mezzo |
| `python3 tests/ui/run-ui.py` | tutti i test nel browser (16 file) | «Tutti i 1.845 controlli superati.» | circa 19 minuti |
| `python3 tests/ui/mutate-ios.py` | rompe 20 punti del popup dell'asino e vuole che `ui_test_ios.py` fallisca per il motivo giusto | «RISULTATO: 20 su 20 rotture rilevate, ognuna per il motivo giusto.» | circa 7 minuti |
| `python3 tests/ui/mutate-theme.py` | **(V1.5)** rompe 20 punti del tema nel browser (tema di serie, colori, barra del browser, salvataggio, ripristino, copia di sicurezza, lingua, script della testa…) e vuole che `ui_test_theme.py` fallisca per il motivo giusto | «RISULTATO: 20 su 20 rotture rilevate, ognuna per il motivo giusto.» | circa 4 minuti |
| `python3 tests/ui/upgrade_from_1_4.py CARTELLA_release_della_V1.4` | **(V1.5)** installa la V1.4 su un sito locale con il telefono finto in tema chiaro, salva un piano e delle impostazioni, mette al suo posto la V1.5 e controlla che i dati restino identici e che l'app parta scura; poi confronta i 18 colori di ogni tema | «TUTTO OK: 33 controlli superati.» | circa 26 secondi |

Per lanciarne uno solo nel browser: `python3 tests/ui/run-ui.py ui_test_ios` (senza `.py`); l'elenco dei 16 file è in `tests/ui/run-ui.py`. Le due prove della V1.5 che si lanciano da sole (`mutate-theme.py`, `upgrade_from_1_4.py`) non sono in `run-ui.py`. «CARTELLA_release_della_V1.4» è la cartella `release/` della V1.4 (7 file): sta nello ZIP `Donkey-Level-V1.4.zip`; qui dentro c'è soltanto il suo file HTML, in `archivio/`. Le schermate di prova si salvano in `tests/ui/_out/` (non fanno parte del progetto).
**Avvertenza sui tempi.** Un controllo misura che il raglio arrivi 4 secondi dopo il verde (ammesso da 3,95 a 4,5 secondi, letto con un controllo ogni 25 ms). Se il computer è occupato in quel momento può dare 3,93 e **fallire senza che l'app sia cambiata**: è successo una volta durante la chiusura (`docs/verifiche/2026-12-05_V1.3.3-stabile.md`; `PROJECT_STATE.md` §10, n. 13 e n. 34). Se succede, rilancia **solo quel file**, `python3 tests/ui/ui_test_bray.py`, a computer libero, prima di cercare un difetto.

## 6. Come si fa una versione nuova

1. **Chiedi che cosa vuole l'utente** e fai **una modifica per volta, piccola**, con il suo test (`PROJECT_STATE.md` §13, n. 6). Non toccare altro: l'utente lo ha chiesto più volte («non toccare null'altro nel codice»).
2. **Copia l'intera cartella** in una cartella nuova (per esempio `DonkeyLevel-V1.6/`, o `DonkeyLevel-V1.5.1/` per una correzione) e **lavora lì**. Non scrivere mai nella cartella della V1.5 né in quelle delle versioni precedenti.
3. Nella cartella nuova la V1.5 va in `archivio/` (con il suo nome, `DonkeyLevel_V1.5.html`, **senza cambiarla**); il file ufficiale nuovo sta nella radice.
4. Modifica **solo `src/`** (`src/template.html`, `src/pwa/`, `src/assets/`, `src/fonts/`). Poi `node tools/build.mjs` (scrive in `build/`), prova da lì (da `https` o `localhost`: sensori e service worker non funzionano da `file://`), e copia i 7 file in `release/` della cartella nuova.
5. Prima di consegnare, **come per ogni versione** (`PROJECT_STATE.md` §13, n. 5): numero di versione nel piè di pagina (HTML **e** la sua voce in `EN`), nome della cache in `src/pwa/sw.js`, `package.json`, `CHANGELOG.md` (voce nuova in alto), `SHA256SUMS.txt`, le parti di `PROJECT_STATE.md` che sono cambiate. I test che citano i nomi di versione e di cache vanno adattati: `ui_test_install.py`, `ui_test_v7.py`, `ui_test_share.py`, `ui_test_support.py`, `pwa_test.py`, `run-ui.py` (le descrizioni), e `_paths.py` e `tools/verify-release.mjs` per il nome del file ufficiale. Se la versione nuova cambia **di nuovo** un nome, vanno adattati anche i test che lo leggono (`ui_test_lang.py`, `pwa_test.py`, `pwa_subpath_test.py`, `test-i18n.mjs`, `test-pwa.mjs`) e il dizionario `EN` (`PROJECT_STATE.md` §13, n. 16).
   Due prove sono legate al passaggio V1.4 → V1.5: `tests/ui/upgrade_from_1_4.py` (aggiornamento e colori) va adattato (la V1.5 diventa la «vecchia») o tolto; `tests/ui/mutate-theme.py` cerca nel file `release/index.html` dei pezzi di testo precisi (ogni rottura deve trovarne **uno solo**): se il codice del tema cambia, adattali. I tre strumenti della V1.4 (`tools/verify-rename.mjs`, `tests/ui/upgrade_from_1_3_3.py`, `tests/ui/layout_rename_check.py`) sono rimasti nella cartella della V1.4.
   Le impronte si rifanno così: `grep -v '^#' SHA256SUMS.txt | sed 's/^[0-9a-f]*  //' | xargs sha256sum` stampa le righe nuove (poi si rimettono in testa le righe che cominciano con `#`, adattate).
6. **Lancia tutti i controlli del §5** (e adatta quelli che citano la versione). Dichiara nei documenti che cosa **non** hai provato.
7. **Confeziona** lo ZIP lasciando fuori `build/`, `tests/ui/_out/`, `__pycache__/` e `*.pyc` (`zip -r -X -q ZIP CARTELLA -x 'CARTELLA/build/*' 'CARTELLA/tests/ui/_out/*' '*/__pycache__/*' '*.pyc'`); se serve il pacchetto per GitHub, uno ZIP **piatto** con i 7 file di `release/`. Consegnalo come file, **non pubblicarlo da nessuna parte**.

## 7. Patti di lavoro con l'utente (emersi in questa chat: riconfermali se hai dubbi)

* **Italiano**, messaggi **brevi e chiari**, leggibili da telefono; si comincia da ciò che è stato fatto.
* **Onestà su ciò che è solo simulato** o non provato su un telefono vero: va scritto, nei messaggi e nei documenti (come fanno il `CHANGELOG.md` e `PROJECT_STATE.md` §10).
* **Non creare repository GitHub e non pubblicare né ospitare nulla senza permesso**: i file si consegnano come ZIP o allegati. L'utente pubblica da sé.
* **Modifiche piccole, una alla volta, giustificate e provate**; le versioni precedenti restano intatte.
* Se l'utente chiede di **non fare certi test** (è successo per la V1.3.3, perché «sarebbero inutili e lenti»), si rispetta, **si scrive** nei documenti che cosa non è stato rieseguito, e le prove si rifanno alla prima occasione (per la V1.3.3: alla chiusura stabile).
* **Anche per la V1.4** l'utente ha chiesto «riesci a farlo senza rifare test?» (07:37; per la V1.3.3 aveva scritto «non fare altri test (sarebbero inutili e lenti)»). La frase «ho già visto che è troppo lungo» (07:52) sembra riferirsi al **nome** «Ciuchino Camper Level», non ai test. Per la V1.4 sono state fatte le prove mirate e un confronto byte per byte con la V1.3.3; **non** erano stati rieseguiti cinque file del browser (349 controlli) e le 20 rotture del popup (`docs/verifiche/2026-12-06_V1.4.md`).
* **Per la V1.5** l'utente non ha chiesto di saltare nessuna prova: la serie è stata rifatta **tutta**, compresi i cinque file e le 20 rotture del popup che mancavano alla V1.4 (`docs/verifiche/2026-12-06_V1.5.md`).

## 8. Cose aperte (nessuna è stata decisa)

1. **Rendere stabile la V1.5?** Le prove sono state rifatte tutte (`docs/verifiche/2026-12-06_V1.5.md`): resta la decisione dell'utente e, se la prende, scrivere «stabile» nei documenti e consegnare uno ZIP con quel nome, come si fece per la V1.3.3. Se invece volesse una dichiarazione che valga anche per il telefono vero, mancano le prove sul Pixel (n. 9).
2. **Il nome sul telefono, mai provato su un telefono vero.** Come appare «Donkey Level» sull'icona e sotto l'icona, se Chrome lo aggiorna da solo sull'app già installata (non è provato quanto ci mette: `README.md`, sezione V1.4) o se conviene disinstallare e reinstallare. L'utente ha accettato che l'icona dica «Donkey Level» mentre dentro l'app, in italiano, si legge «Ciuchino Level».
3. **Le schermate in `docs/screenshots/`**: le prime 14 sono quelle della V1.3.3 e mostrano ancora «Camper in Piano»; le due della V1.5 (15 e 16, il riquadro «Tema») mostrano il nome nuovo.
4. **Il popup per iPhone e iPad non è mai stato visto su un iPhone o un iPad veri.** Da provare, se qualcuno ne ha uno (o a distanza). `PROJECT_STATE.md` §10, n. 32 e 35.
5. **La prova sul campo** della livella (terreno già in piano, cunei, piani salvati): `PROJECT_STATE.md` §10.1, mai eseguita.
6. **Il titolo del link PayPal** contiene «beacoup» (in francese «beaucoup»): è dentro il link dato dall'utente e **non è stato corretto**; se vuole correggerlo serve un link nuovo da lui (§10, n. 33).
7. **Il repository GitHub non è stato toccato** e il suo nome (`App_Livella_Pva_V2`, dentro `SHARE_URL`) non dice «Donkey Level». Se l'utente lo rinomina, l'indirizzo dell'app cambia: servirebbe una versione nuova con `SHARE_URL` nuovo e l'app andrebbe reinstallata dal nuovo indirizzo (§10, n. 37). Niente è stato pubblicato.
8. **I problemi noti** (non corretti, solo documentati) sono in `PROJECT_STATE.md` §10: leggerli prima di proporre modifiche.
9. **Il tema sul telefono vero, mai provato** (V1.5): come si vedono i due temi sul Pixel, la schermata di avvio scura dell'app installata (il manifest non può seguire l'interruttore) e quando Chrome aggiorna i colori dell'app già installata. `PROJECT_STATE.md` §10, n. 39; §10.1, n. 13.
10. **Nessuna scelta «Automatico»** (che segua il telefono): non era stata chiesta («di default parte il tema scuro»); se serve si aggiunge con poco (`PROJECT_STATE.md` §13, n. 17). **Chi ha il telefono in tema chiaro vede l'app scura dopo l'aggiornamento dalla V1.4** finché non sceglie «Chiaro»: è voluto, ma va saputo.

## 9. Testo pronto da incollare nella chat nuova

> Riprendo il progetto «Donkey Level» (l'app web che in italiano si legge «Ciuchino Level», una livella per camper per il mio Pixel 9 Pro XL). Ti allego lo ZIP `Donkey-Level-V1.5.zip`. Prima di fare qualsiasi cosa estrailo, leggi `RIPARTIRE_QUI.md`, `README.md` e `PROJECT_STATE.md` (§0, §10, §11, §13) e lancia `node tools/verify-release.mjs` e `node tests/run-all.mjs`. La V1.5 non è dichiarata stabile (l'ultima stabile è la V1.3.3, in `archivio/`; della V1.5 la serie di prove è completa) e non si modifica: ogni cambiamento è una versione nuova in una cartella nuova, copiata da questa. Rispondi in italiano, breve, leggibile da telefono; dimmi chiaramente che cosa è solo simulato e non provato su un telefono vero; non creare repository né pubblicare nulla senza il mio permesso. Per ora non cambiare niente: dimmi che cosa hai capito, che cosa hai controllato e che cosa mi chiedi.
> *(poi scrivi qui che cosa vuoi fare, per esempio: «Voglio dichiarare stabile la V1.5»)*

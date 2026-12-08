# Tolleranza automatica dal terreno — la ricerca su Mapbox e le regole dell'app (V1.7)

Documento della V1.7 (2026-12-07). Dice **che cosa risponde Mapbox**, **come l'app trasforma la risposta in un terreno e in una tolleranza**, **quando e quanto spesso chiede**, **che cosa parte dal telefono**, e **che cosa non si sa ancora**. Le regole stanno nel blocco `TERRAIN` di `src/template.html` (calcoli) e nella sezione «Terreno: il servizio» (rete e GPS); le prove sono in `tests/test-terrain.mjs` (calcoli) e `tests/ui/ui_test_terrain.py` (nella pagina).

> **Onestà prima di tutto.** Il servizio vero di Mapbox **non è mai stato chiamato** durante il lavoro: serve un token dell'utente e l'ambiente di lavoro non raggiunge `api.mapbox.com`. Tutte le prove usano risposte **finte, scritte secondo lo schema documentato**. Che cosa risponde davvero Mapbox in un parcheggio, su una pista o su un prato si vedrà solo con un token vero, sul campo (vedi §7).

---

## 1. Che cosa è stato chiesto

Con il camper fermo, l'app deve chiedere a Mapbox (**Tilequery API**) che terreno c'è sotto e **regolare da sola la tolleranza** della bolla: più stretta sull'asfalto, più larga dove il fondo è irregolare. Dettagli voluti dall'utente: interruttore «Tolleranza automatica» in Impostazioni (spento di serie; con l'automatico acceso il cursore resta ma diventa grigio); sulla pagina del camper l'icona del terreno rilevato, a tema; un tocco sull'icona spegne l'automatico (torna la tolleranza delle impostazioni) e un altro tocco lo riaccende; icona «?» se la risposta è inattesa (si usa l'ultima tolleranza scelta); simbolo «nessuna rete» se manca la rete; una richiesta ogni **15 secondi** al massimo; da **±0,5°** (asfalto) a **±1,5°** (molto dissestato) fino al valore massimo per la roccia.

## 2. Che cosa offre Mapbox (letto sulla documentazione ufficiale, vedi §8)

**La richiesta** (Tilequery API, tileset `mapbox.mapbox-streets-v8`):

```
GET https://api.mapbox.com/v4/mapbox.mapbox-streets-v8/tilequery/{lon},{lat}.json
    ?radius=25&limit=30&dedupe=true&layers=road,landuse&access_token=pk.…
```

- Le coordinate vanno **prima la longitudine, poi la latitudine**. L'app ne manda 5 decimali (circa 1 metro).
- `radius` (metri, di serie 0 = solo «il punto è dentro un'area»), `limit` (da 1 a 50, di serie 5), `dedupe` (di serie sì), `layers` (elenco di strati; quelli che mancano si saltano), `geometry` (`polygon`, `linestring`, `point`).
- Servono **strade e aree**: con `radius=0` si avrebbero solo le aree che contengono il punto; con 25 m si prendono anche le strade vicine.
- **Limite**: 600 richieste al minuto (l'app ne fa al massimo 4). Le risposte portano `max-age=43200` (12 ore sul dispositivo): l'app chiede `cache: 'no-store'`, quindi non le conserva.

**La risposta** è una GeoJSON `FeatureCollection`. Ogni elemento ha le proprietà del suo strato più `properties.tilequery`:

| Campo | Significato |
|---|---|
| `tilequery.layer` | lo strato (`road`, `landuse`…) |
| `tilequery.distance` | distanza approssimata in metri; **0 = il punto è dentro la geometria** (area) |
| `tilequery.geometry` | `point`, `linestring` o `polygon` |

**Errori documentati:** 200 con elenco vuoto (strato inesistente o niente vicino), **401** token mancante o non valido, **403** problema dell'account o token limitato per indirizzo, **404** tileset o tessera inesistente, **422** parametro non valido, **429** troppe richieste.

### Che cosa sa Mapbox Streets v8 del terreno

Mapbox Streets v8 è costruito sui dati di OpenStreetMap: dice **che tipo di cosa è** un luogo (strada, parcheggio, prato, sabbia…), **non com'è il fondo in quel punto**.

- **Strato `road`** (campi principali: `class`, `type`, `structure`, `oneway`, `toll`…). Classi: `motorway`, `trunk`, `primary`, `secondary`, `tertiary` (e i `_link`), `street`, `street_limited`, `pedestrian`, `service`, `track`, `path`, `construction`, `ferry`, binari, funivie, `golf`, rotonde e incroci. Per la classe **`track`** il campo `type` porta il **grado del fondo di OpenStreetMap**: `track:grade1` (fondo solido) … `track:grade5` (fondo molle); `track` senza grado esiste. **Non c'è un campo «asfaltata / non asfaltata»** (la documentazione non ha un campo `surface`: l'avevo previsto, l'ho tolto dal codice).
- **Strato `landuse`** (20 classi): `parking`, `rock`, `sand`, `grass`, `park`, `pitch`, `agriculture`, `wood`, `scrub`, `residential`, `commercial_area`, `industrial`, `airport`, `facility`, `school`, `hospital`, `cemetery`, `glacier`, `piste`, `aboriginal_lands`.
- **Non c'è** niente su fango, neve, ghiaccio, bagnato, pendenza, solidità del suolo. Le curve di livello e l'altezza stanno in altri tileset, che l'app non usa.

## 3. Come l'app trasforma la risposta in un terreno

Sei terreni, dal più liscio al più duro. **La tolleranza di ognuno è nella tabella `TERRAIN_TOL`** (frozen); la roccia è il massimo che l'app ammette (il cursore delle impostazioni va da 0,2° a 2°).

| Terreno | Tolleranza | Che cosa dice Mapbox (regola) |
|---|---|---|
| **Asfalto** (strada) | **±0,5°** | strada carrabile (`motorway`…`street`, `street_limited`, `service`, `pedestrian`, rotonde, incroci) entro la portata; oppure area `parking`, o aree di città (`residential`, `commercial_area`, `industrial`, `airport`, `facility`, `school`, `hospital`) |
| **Ghiaia** (sterrato compatto) | **±0,8°** | pista `track:grade1` o `track:grade2` |
| **Terra o erba** | **±1,0°** | pista `track:grade3` o senza grado; aree `grass`, `park`, `pitch`, `agriculture` |
| **Sabbia** | **±1,2°** | area `sand` |
| **Dissestato** | **±1,5°** | pista `track:grade4` o `track:grade5`; aree `wood`, `scrub` |
| **Roccia** | **±2,0°** | area `rock` |

Le sei tolleranze: 0,5 (asfalto) e 1,5 (molto dissestato) sono i due valori dati dall'utente; **2,0** è «il valore massimo» per la roccia (il massimo del cursore); **0,8 / 1,0 / 1,2** sono i passi intermedi scelti da me (da confermare, si cambiano in `TERRAIN_TOL`).

**Ordine delle regole** (`terrainClassify`):

1. La risposta deve avere la forma documentata (FeatureCollection; ogni elemento con `properties.tilequery.layer` testo e `.distance` numero ≥ 0). **Basta un elemento fuori schema e non si decide niente** (icona «?»).
2. **Una strada carrabile entro la portata** vince: si prende la più vicina. La portata è `min(15, max(8, 4 + incertezza del GPS))` metri: la strada è una linea, il camper ci sta di lato e il GPS sbaglia di qualche metro.
3. Altrimenti le **aree che contengono il punto** (`distance` = 0): se sono più d'una vince la prima di questa lista (la più precisa): parcheggio, roccia, sabbia, bosco, macchia, erba, parco, campo sportivo, agricoltura, poi le aree di città.
4. Sentieri, binari, traghetti, cantieri, cimiteri, ghiacciai, piste da sci e terre aborigene **non dicono niente sul suolo** e non contano.
5. Nessun elemento utile: «?» con il motivo.

**Una cosa da sapere:** le aree di città (`residential`, ecc.) sono **presunte asfaltate**. Se in realtà il fondo è sterrato, l'app è più severa del necessario (±0,5°): sbaglia nel verso prudente.

### Le icone (11)

Sei terreni (asfalto: strada con linea di mezzeria; ghiaia: sassolini; terra o erba: fili d'erba; sabbia: dune; dissestato: fondo a gradini con massi; roccia: masso a facce) e cinque stati: **?** (risposta inattesa o token mancante), **nessuna rete** (barre sbarrate), **niente GPS** (segnaposto sbarrato), **in attesa** (orologio), **auto spento** (tasto di accensione). Il disegno è nel codice (`TERRAIN_ICON`, viewBox 32 × 32, tratto `currentColor`): niente immagini, niente file in più, colori del tema.

### Che cosa vale la bolla quando manca il terreno

| Situazione | Icona | Tolleranza |
|---|---|---|
| terreno riconosciuto | il terreno | quella della tabella |
| automatico spento (interruttore o tocco sull'icona) | «Auto spento» (solo dopo il tocco) | quella delle impostazioni |
| token mancante, risposta vuota o inattesa, token rifiutato (401/403), troppe richieste (429), errore del server | **?** | quella delle impostazioni (l'ultima scelta a mano, non quella di serie) |
| nessuna rete (anche richieste che falliscono, o 10 secondi senza risposta) | nessuna rete | quella delle impostazioni |
| GPS negato, assente, debole (> 30 m) o senza posizioni recenti | niente GPS | quella delle impostazioni |
| camper in movimento, o fermo da poco | in attesa | quella delle impostazioni |

## 4. Quando e quanto spesso chiede

- **Solo con il camper fermo**: velocità del GPS sotto 1 m/s e le posizioni degli ultimi 8 secondi non si allontanano più di 5 m (o 1,5 volte l'incertezza, al massimo 12 m); senza la velocità servono almeno 3 secondi di posizioni quasi uguali.
- **Solo con una posizione buona** (incertezza ≤ 30 m, non più vecchia di 10 secondi), **con la pagina visibile** e **con la rete**.
- **Mai due richieste a meno di 15 secondi** (anche spegnendo e riaccendendo l'automatico: il tempo dell'ultima richiesta si ricorda). Dopo errori di fila: 15 secondi dopo il primo, poi 30, poi sempre 60; dopo «troppe richieste» (429) almeno 60 secondi; un token rifiutato (401/403) **non si ripete** finché non si cambia il token.
- **Se il camper non si muove si riusa la risposta**: nuova richiesta solo se si è spostato di più di 10 metri. *Questa è una scelta mia, diversa dal «ogni 15 secondi» alla lettera: ferma nello stesso punto la risposta non cambia, e non c'è motivo di consumare richieste.* Si cambia con `TERRAIN_MOVE_M`.
- Una risposta vale ancora fino a 25 m dal punto della richiesta; oltre, l'icona torna «in attesa».
- Con la pagina nascosta (telefono in tasca) il GPS e le richieste si fermano e ripartono al ritorno.
- Il **GPS ad alta precisione resta acceso finché l'automatico è acceso e l'app è visibile**: consuma batteria (vedi §7).

Consumo di richieste: al massimo 4 al minuto, quindi 240 all'ora di **uso continuo a camper fermo**; da fermo nello stesso posto ne parte una sola. Il prezzo e le richieste gratuite al mese si leggono sulla pagina dei prezzi di Mapbox (oggi non sono riuscito ad aprirla: la guida ufficiale dice solo che il Tilequery si paga «a richieste»); con l'uso previsto (qualche richiesta per ogni sosta) il numero resta piccolo.

## 5. Che cosa parte dal telefono

- **A Mapbox** (`api.mapbox.com`, HTTPS): il **token** (nell'indirizzo), le **coordinate** del punto (5 decimali) e, come per ogni richiesta web, l'indirizzo IP e l'indirizzo della pagina. **Nient'altro**: niente cookie (`credentials: 'omit'`), niente cache (`cache: 'no-store'`), nessun dato dell'app, della livella o del piano.
- **«Prova il token»** manda una richiesta a un **punto fisso (Roma)**, non alla posizione dell'utente, e rispetta anche lui i 15 secondi.
- **Sul telefono** si salva, nel `localStorage` dell'app sotto la chiave `terrain` (separata da `settings`): acceso/spento, «avviso letto», icona sì/no, **il token**. **Le risposte di Mapbox non si salvano da nessuna parte** (né nel salvataggio, né nella memoria del service worker, che ignora le richieste ad altri siti).
- **Il token non entra nella copia di sicurezza** (`exportData` è identico alla V1.6) e **«Ripristina impostazioni predefinite» non lo cancella** (è del telefono, non un'impostazione) ma spegne l'automatico.
- Il token deve essere **pubblico** (`pk.…`). Un token segreto (`sk.…`) o temporaneo (`tk.…`) viene **rifiutato** con la spiegazione: in un'app che chiunque può aprire e leggere, un token segreto non va messo mai. Consiglio: nell'account Mapbox **limitare il token all'indirizzo dell'app** (la richiesta porta l'indirizzo della pagina: da un file aperto direttamente dal telefono, `file://`, un token limitato per indirizzo verrebbe rifiutato con 403) e dargli solo ciò che serve alla lettura delle mappe.
- La prima volta che si accende, una domanda spiega che cosa si manda a Mapbox (token, coordinate, ogni 15 secondi, GPS) e che le risposte non si salvano; senza «Attiva» non parte niente. Sulla pagina del camper, con l'automatico acceso, compare la nota **«Terreno: dati © Mapbox © OpenStreetMap»** (attribuzione richiesta da Mapbox).

## 6. Licenza e condizioni di Mapbox (da leggere, decide l'utente)

Ho letto le condizioni dei prodotti Mapbox nella versione del **21 luglio 2026**; la versione **del 20 ottobre 2026** (un PDF) **non sono riuscito ad aprirla**: va riletta prima di un uso serio.

- **Le risposte non vanno conservate** (§1.9(v) di quella versione): l'app non le salva (vedi §5).
- **Uso «a bordo di veicoli»** (§1.2.1 e §1.2.2): il testo è ambiguo per un'app che gira sul telefono di un camper **fermo** e non fa navigazione. **Non è una questione tecnica: è una decisione dell'utente**, da chiarire con Mapbox o con un legale se l'app diventa un prodotto. Per l'uso personale con il proprio token gratuito il rischio è il proprio.
- **Consenso dell'utente finale e attribuzione** (§1.11 e le regole di attribuzione): la domanda alla prima accensione e la nota © Mapbox © OpenStreetMap sono lì per questo.
- Il token è **dell'utente**, con il suo account e i suoi costi: l'app non ne porta uno suo, e nessuno ha caricato, creato o pubblicato niente per averlo.

## 7. Limiti e cose non verificate

1. **Nessuna chiamata vera a Mapbox.** Risposte finte secondo lo schema documentato; non so che cosa torna davvero in un parcheggio qualunque (per esempio se una strada interna mappata come `service` risponde con `class: service`; lo schema dice di sì).
2. **Il terreno è una stima dalla mappa, non una misura.** Un parcheggio mappato come `parking` può essere ghiaia; una pista senza grado è «terra» per ipotesi. Con il fango, la neve o il bagnato l'app non sa niente: guardare sempre dove si appoggiano le ruote.
3. **Il GPS dà ±5–10 m** e **una strada vicina (entro 8–15 m) prevale sull'area in cui si è**. Su un prato accanto a una strada l'app dice «asfalto» (±0,5°, più severa: sbaglia nel verso prudente); su un parcheggio accanto a una pista dice «terra», «ghiaia» o «dissestato» (più larga: sbaglia nel verso opposto).
4. **Il token pubblico di prova** («Default public token») e i permessi (scope) per il Tilequery non sono stati verificati: se «Prova il token» risponde 401/403, il token ha un limite d'indirizzo o non ha il permesso.
5. **Batteria.** Con l'automatico acceso e l'app visibile il GPS è in alta precisione; non è stata misurata la durata della batteria. Spegnere l'automatico (interruttore o tocco sull'icona) ferma subito il GPS.
6. **Solo prove sul computer**: Chrome del computer, GPS e rete finti, orologio simulato; non un telefono vero, non un camper vero, non un Pixel 9 Pro XL.
7. **La roccia a ±2°** è il massimo del cursore e resta una tolleranza larga: una bolla «in piano» entro ±2° è pensata per «stare fermi e stabili», non per il frigorifero a gas.
8. **Il piè di pagina dell'app dice ancora «i dati restano su questo telefono»** (testo dell'utente, non cambiato): vale per i dati salvati (piani, impostazioni). Con l'automatico acceso la posizione e il token vanno a Mapbox, e lo dicono la domanda della prima accensione, la nota sotto l'icona e il testo in Impostazioni. Se l'utente vuole, si corregge la riga.

## 8. Fonti (aperte il 2026-12-07 salvo dove detto)

- Mapbox, **Tilequery API** (richiesta, parametri, risposta, errori, limite di 600 richieste al minuto, intestazioni di cache): <https://docs.mapbox.com/api/maps/tilequery/>
- Mapbox, **Mapbox Streets v8, riferimento dei tileset** (strato `road`: campi, classi e tipi; strato `landuse`: le 20 classi): <https://docs.mapbox.com/data/tilesets/reference/mapbox-streets-v8/>
- Mapbox, **guida ai prezzi** («le richieste di Tilequery si misurano in richieste API»; non riporta numeri): <https://docs.mapbox.com/accounts/guides/pricing/>
- Mapbox, **Product Terms** (pagina dei termini: <https://www.mapbox.com/legal/product-terms>; il testo è in un PDF). Letti nella sessione precedente (versione 21 luglio 2026), non riaperti oggi; la versione del 20 ottobre 2026 non si è aperta.
- Mapbox, **token di accesso** (pubblici `pk.`, segreti `sk.`, temporanei `tk.`; limiti per indirizzo): <https://docs.mapbox.com/accounts/guides/tokens/>
- OpenStreetMap, **`tracktype`** (i gradi 1–5 del fondo delle piste): <https://wiki.openstreetmap.org/wiki/Key:tracktype>

## 9. Dove si cambia che cosa

| Voglio cambiare… | Dove |
|---|---|
| una tolleranza, il nome o la descrizione di un terreno | `TERRAIN_TOL`, `TERRAIN_NAME`, `TERRAIN_DESC` (e le voci inglesi nel dizionario) |
| che cosa diventa una classe di Mapbox | `TERRAIN_ROAD_PAVED`, `TERRAIN_TRACK`, `TERRAIN_LANDUSE`, `TERRAIN_LANDUSE_ORDER` |
| i 15 secondi, il minuto dopo un 429, i 10 secondi di attesa | `TERRAIN_GAP_MS`, `TERRAIN_RATE_MS`, `TERRAIN_TIMEOUT_MS` |
| i 10 m prima di rifare la richiesta, i 25 m di validità | `TERRAIN_MOVE_M`, `TERRAIN_KEEP_M` |
| quando il camper è «fermo» | `TERRAIN_SPEED_MAX`, `TERRAIN_STILL_MS`, `TERRAIN_STILL_MIN_MS` |
| lo strato o il tileset | `TERRAIN_TILESET`, `TERRAIN_LAYERS`, `TERRAIN_RADIUS`, `TERRAIN_LIMIT` |

Dopo ogni modifica: `node tools/build.mjs && cp build/* release/ && node tools/build.mjs --check`, poi `node tests/run-all.mjs` e `node tests/mutation-check.mjs`.

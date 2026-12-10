import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, math, sys
from playwright.sync_api import sync_playwright

ROOT = UI_OUT
URL = sys.argv[1] if len(sys.argv) > 1 else 'file://' + os.path.join(REL_DIR, 'index.html')
fails = []

def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond:
        fails.append(name)

# Bluetooth e USB finti: la pagina li usa come se fossero veri.
MOCK = """
(() => {
  const B = window.__ble = { calls: [], services: [], chars: [], connectCount: 0, disconnects: 0, failConnect: false, noService: false, cancel: false, onlyService: null, onlyChar: null };
  // forma completa di un codice Bluetooth, scritta qui secondo la specifica (base standard …00805f9b34fb), indipendente dall'app
  const canon = u => typeof u === 'number' ? '0000' + u.toString(16).padStart(4, '0') + '-0000-1000-8000-00805f9b34fb' : String(u).toLowerCase();
  window.__canon = canon;
  const notFound = (m) => Object.assign(new Error(m), { name: 'NotFoundError' });
  const ch = new EventTarget();
  ch.value = null; ch.started = 0;
  ch.startNotifications = async function () { ch.started++; return ch; };
  const dev = new EventTarget();
  dev.name = 'IMU-Camper';
  dev.gatt = {
    connected: false,
    async connect() {
      B.connectCount++;
      if (B.failConnect) throw Object.assign(new Error('GATT Server is disconnected.'), { name: 'NetworkError' });
      this.connected = true;
      return { getPrimaryService: async (u) => {
        B.services.push(u);
        if (B.noService || (B.onlyService && canon(u) !== B.onlyService)) throw notFound('No Services matching UUID ' + u + ' found in Device.');
        return { getCharacteristic: async (c) => { B.chars.push(c); if (B.onlyChar && canon(c) !== B.onlyChar) throw notFound('No Characteristics matching UUID ' + c + ' found in Service.'); return ch; } };
      } };
    },
    disconnect() { this.connected = false; B.disconnects++; }
  };
  Object.defineProperty(navigator, 'bluetooth', { configurable: true, value: window.__noBluetooth ? undefined : {
    async requestDevice(opts) {
      B.calls.push(opts);
      if (B.cancel) throw Object.assign(new Error('User cancelled the requestDevice() chooser.'), { name: 'NotFoundError' });
      return dev;
    } } });
  window.__g = [0, 0, 1];
  window.__bleEmit = (bytes) => { const u8 = Uint8Array.from(bytes); ch.value = new DataView(u8.buffer); ch.dispatchEvent(new Event('characteristicvaluechanged')); };
  window.__bleDrop = () => { dev.gatt.connected = false; dev.dispatchEvent(new Event('gattserverdisconnected')); };
  const n = () => (Math.random() - 0.5) * 0.0006;
  const enc = s => Array.from(new TextEncoder().encode(s));
  const s16 = v => { const x = Math.round(v) & 0xffff; return [x & 0xff, x >> 8]; };
  window.__startText = (hz, fmt) => {
    clearInterval(window.__feed);
    window.__feed = setInterval(() => {
      const g = window.__g.map(v => v + n());
      window.__bleEmit(enc(fmt === 'ms2' ? g.map(v => (v * 9.80665).toFixed(4)).join(',') + '\\r\\n' : g.map(v => v.toFixed(5)).join(',') + '\\n'));
    }, 1000 / hz);
  };
  window.__startWit = (hz) => {
    clearInterval(window.__feed);
    window.__feed = setInterval(() => {
      const g = window.__g.map(v => v + n());
      window.__bleEmit([0x55, 0x61, ...g.flatMap(v => s16(v / 16 * 32768)), ...s16(0), ...s16(0), ...s16(0), ...s16(0), ...s16(0), ...s16(0)]);
    }, 1000 / hz);
  };
  window.__startCustom = (hz) => {
    clearInterval(window.__feed);
    window.__feed = setInterval(() => {
      const g = window.__g.map(v => v + n());
      window.__bleEmit([0xaa, 0xbb, ...g.flatMap(v => s16(v * 16384))]);
    }, 1000 / hz);
  };
  window.__stopFeed = () => clearInterval(window.__feed);

  // porta seriale finta
  const S = window.__serial = { opens: [], closes: 0, granted: !!window.__granted };
  const port = { readable: null,
    async open(o) { S.opens.push(o); let c; this.readable = new ReadableStream({ start(x) { c = x; } }); window.__serialCtrl = c; },
    async close() { S.closes++; this.readable = null; } };
  Object.defineProperty(navigator, 'serial', { configurable: true, value: window.__noSerial ? undefined : Object.assign(new EventTarget(), {
    async requestPort() { if (S.cancel) throw Object.assign(new Error('No port selected by the user.'), { name: 'NotFoundError' }); return port; },
    async getPorts() { return S.granted ? [port] : []; } }) });
  window.__startSerial = (hz) => {
    clearInterval(window.__sfeed);
    window.__sfeed = setInterval(() => {
      const g = window.__g.map(v => v + n());
      try { window.__serialCtrl.enqueue(new TextEncoder().encode(g.map(v => v.toFixed(5)).join(' ') + '\\n')); } catch (e) {}
    }, 1000 / hz);
  };
  window.__unplug = () => { clearInterval(window.__sfeed); try { window.__serialCtrl.error(new Error('device lost')); } catch (e) {} port.readable = null; };
})();
"""

def evec(pitch, roll, off_p=0.7, off_r=-0.4):
    X = math.sin(math.radians(pitch + off_p)); Y = math.sin(math.radians(roll + off_r))
    return [X, Y, math.sqrt(max(0, 1 - X * X - Y * Y))]

def set_g(page, v):
    page.evaluate('(v) => { window.__g = v; }', v)

def new_page(browser, extra='', w=412, h=915, scheme='light'):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, color_scheme=scheme, locale='it-IT')
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(extra + MOCK)
    page = ctx.new_page()
    page.errors = []
    page.on('console', lambda m: page.errors.append(m.text) if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.goto(URL)
    return page

def tab(page, name):
    page.click(f'.tabbar button[data-tab="{name}"]')

def memorize(page, name):
    tab(page, 'planes')
    page.fill('#planeName', name)
    page.click('#capBtn')
    page.wait_for_timeout(5800)
    msg = page.text_content('#capMsg')
    tab(page, 'level')
    page.wait_for_timeout(1000)
    return msg

def lifts(page):
    rows = page.locator('#lifts .lift')
    return [rows.nth(i).inner_text().replace('\n', ' ') for i in range(rows.count())]

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- A. Bluetooth, testo semplice ----------
    page = new_page(browser)
    page.wait_for_timeout(500)
    tab(page, 'setup')
    check('Impostazioni: pannello sensore con 2 sorgenti (V2.1: USB nascosto)', page.locator('#srcSeg button').count() == 2)
    check('telefono scelto di default', page.get_attribute('#srcSeg button:nth-child(1)', 'aria-checked') == 'true' and not page.is_visible('#extBox'))
    page.click('#srcSeg button:nth-child(2)')
    check('Bluetooth: pannello visibile', page.is_visible('#extBox'))
    check('Bluetooth: non collegato', page.text_content('#extTitle') == 'Non collegato', page.text_content('#extTitle'))
    check('Bluetooth: profilo di default testo semplice', page.input_value('#fProfile') == 'text')
    page.screenshot(path=f'{ROOT}/e1_setup_ble.png', full_page=True)
    tab(page, 'level')
    check('Livella: chip non collegato', page.text_content('#chipTxt') == 'Non collegato', page.text_content('#chipTxt'))
    check('Livella: banner sensore non collegato', page.text_content('#bigTxt') == 'Sensore non collegato', page.text_content('#bigTxt'))
    check('Livella: pulsante collega via Bluetooth', page.is_visible('#extBtn') and 'Bluetooth' in page.text_content('#extBtn'), page.text_content('#extBtn'))
    check('Livella: riepilogo sensore', page.text_content('#sumOrientK') == 'Sensore' and 'Bluetooth' in page.text_content('#sumOrient'), page.text_content('#sumOrient'))
    check('Livella: scelta orientamento telefono nascosta', not page.is_visible('#tab-level [data-phone-only]'))
    page.screenshot(path=f'{ROOT}/e2_level_disconnected.png')

    page.click('#extBtn')
    page.wait_for_timeout(400)
    calls = page.evaluate('window.__ble.calls')
    check('requestDevice: tutti i dispositivi + servizio Nordic UART', len(calls) == 1 and calls[0].get('acceptAllDevices') is True and calls[0]['optionalServices'] == ['6e400001-b5a3-f393-e0a9-e50e24dcca9e'], calls)
    check('GATT: caratteristica TX con le notifiche', page.evaluate('window.__ble.chars') == ['6e400003-b5a3-f393-e0a9-e50e24dcca9e'])
    check('chip: attendo i dati', page.text_content('#chipTxt') == 'Attendo i dati…', page.text_content('#chipTxt'))
    page.evaluate('window.__startText(20)')
    set_g(page, evec(0, 0))
    page.wait_for_timeout(1800)
    check('chip: sensore esterno', page.text_content('#chipTxt') == 'Sensore esterno', page.text_content('#chipTxt'))
    check('beccheggio senza piano ~0,7', page.text_content('#pN').startswith('0,7'), page.text_content('#pN'))
    tab(page, 'setup')
    check('stato: collegato a IMU-Camper', page.text_content('#extTitle') == 'Collegato · IMU-Camper', page.text_content('#extTitle'))
    check('stato: misure al secondo', 'misure al secondo' in page.text_content('#extDetail'), page.text_content('#extDetail'))
    check('stato: pulsante Scollega visibile, Collega nascosto', page.is_visible('#extDisc') and not page.is_visible('#extConn'))
    page.screenshot(path=f'{ROOT}/e3_setup_live.png', full_page=True)
    tab(page, 'planes')
    check('Piani: scelta orientamento telefono nascosta', not page.is_visible('#tab-planes [data-phone-only]'))
    check('Piani: passi per il sensore esterno', 'sensore esterno' in page.text_content('#stp2'), page.text_content('#stp2'))
    tab(page, 'level')

    msg = memorize(page, 'Letto')
    check('piano memorizzato col sensore esterno', 'memorizzato' in msg, msg)
    st = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1'))")
    pl = st['planes'][0]
    check('piano: sorgente e dispositivo salvati', pl.get('src') == 'ble' and pl.get('dev') == 'IMU-Camper', pl)
    check('salvato: sorgente e profilo', st.get('src') == 'ble' and st['ext']['profile'] == 'text' and st['ext']['mountX'] == 'front' and st['ext']['mountZ'] == 'up')
    check('in piano', page.text_content('#bigTxt') == 'In piano', page.text_content('#bigTxt'))
    set_g(page, evec(1.2, 1.0))
    page.wait_for_timeout(1500)
    t = lifts(page)
    check('cunei: 2 righe (le due ruote dietro; davanti a terra)', len(t) == 2, len(t))
    check('post. destra 10,0 cm', any('Posteriore destra' in x and '10,0' in x for x in t), t)
    check('post. sinistra 5,0 cm (3,94 cm di differenza, per eccesso al gradino da 2,5)', any('Posteriore sinistra' in x and '5,0' in x for x in t), t)
    check('davanti nessun cuneo (la v6 ne metteva un terzo: ora due bastano)', not any('Anteriore' in x for x in t), t)
    check('beccheggio 1,2 e rollio 1,0', page.text_content('#pN').startswith('1,2') and page.text_content('#rN').startswith('1,0'), (page.text_content('#pN'), page.text_content('#rN')))
    page.screenshot(path=f'{ROOT}/e4_level_live.png')
    tab(page, 'planes')
    check('elenco piani: indica il sensore esterno', 'Sensore esterno (Bluetooth, IMU-Camper)' in page.text_content('#planeList'), page.text_content('#planeList')[:120])
    tab(page, 'level')

    # il segnale cade: si ricollega da solo
    n0 = page.evaluate('window.__ble.connectCount')
    page.evaluate('window.__stopFeed(); window.__bleDrop()')
    page.wait_for_timeout(300)
    check('segnale perso: chip subito', page.text_content('#chipTxt') == 'Connessione persa', page.text_content('#chipTxt'))
    check('segnale perso: banner', page.text_content('#bigTxt') == 'Connessione persa' and 'riprovo' in page.text_content('#subTxt'), page.text_content('#subTxt'))
    page.wait_for_timeout(1800)
    check('ricollegato da solo', page.evaluate('window.__ble.connectCount') == n0 + 1 and page.get_attribute('#extStat', 'data-state') == 'live', page.get_attribute('#extStat', 'data-state'))
    page.evaluate('window.__startText(20)')
    page.wait_for_timeout(900)
    check('dopo il ricollegamento tornano i dati', page.text_content('#chipTxt') == 'Sensore esterno', page.text_content('#chipTxt'))

    # fine dati: banner senza dati
    page.evaluate('window.__stopFeed()')
    page.wait_for_timeout(3600)
    check('senza più dati: banner', page.text_content('#bigTxt') == 'Nessun dato' and 'smesso di inviare' in page.text_content('#subTxt'), (page.text_content('#bigTxt'), page.text_content('#subTxt')))
    page.evaluate('window.__startText(20)')
    page.wait_for_timeout(1500)

    # scollega
    tab(page, 'setup')
    n1 = page.evaluate('window.__ble.connectCount')
    page.click('#extDisc')
    page.wait_for_timeout(2500)
    check('scollega: stato', page.text_content('#extTitle') == 'Non collegato' and page.is_visible('#extConn'), page.text_content('#extTitle'))
    check('scollega: nessun ricollegamento automatico', page.evaluate('window.__ble.connectCount') == n1 and page.evaluate('window.__ble.disconnects') >= 1)
    tab(page, 'level')
    check('dopo scollegato: chip e pulsante', page.text_content('#chipTxt') == 'Non collegato' and page.is_visible('#extBtn'))

    # il piano è del sensore esterno: tornando al telefono compare l'avviso
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(1)')
    page.evaluate("""() => { window.__t = setInterval(() => window.dispatchEvent(new DeviceMotionEvent('devicemotion', { accelerationIncludingGravity: { x: 0, y: 0, z: 9.80665 }, acceleration: { x: 0, y: 0, z: 0 }, interval: 16 })), 16); }""")
    tab(page, 'level')
    page.wait_for_timeout(1500)
    check('telefono: chip sensori attivi', page.text_content('#chipTxt') == 'Sensori attivi', page.text_content('#chipTxt'))
    check('telefono: avviso piano di un altro sensore', 'sensore esterno' in page.text_content('#notice') and 'Memorizza di nuovo' in page.text_content('#notice'), page.text_content('#notice'))
    check('telefono: riepilogo con orientamento', page.text_content('#sumOrientK') == 'Telefono verso' and page.text_content('#sumOrient') == 'Cabina')
    tab(page, 'planes')
    check('telefono: elenco segnala altro sensore', 'altro sensore' in page.text_content('#planeList'))
    page.click('details:has(#bkOut) summary')
    exp = page.input_value('#bkOut')
    check('backup: versione 2 con impostazioni del sensore', '"v":2' in exp and '"ext"' in exp and '"mountX"' in exp, exp[:90])
    check('nessun errore in console (A)', page.errors == [], page.errors)
    page.context.close()

    # ---------- B. Bluetooth: montaggio, WitMotion, UUID personalizzati, errori ----------
    page = new_page(browser)
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(2)')
    page.select_option('#fProfile', 'witmotion')
    check('WitMotion: niente campi avanzati', not page.is_visible('#advBox'))
    check('WitMotion: suggerimento', 'WitMotion' in page.text_content('#profHint'))
    page.select_option('#fMountX', 'left')
    check('montaggio: X sinistra, Z su resta', page.input_value('#fMountZ') == 'up' and page.text_content('#mountMsg') == '')
    page.select_option('#fMountX', 'up')
    check('montaggio: X e Z sullo stesso asse → cambia l’altro e avvisa', page.input_value('#fMountZ') == 'front' and 'stessa direzione' in page.text_content('#mountMsg'), (page.input_value('#fMountZ'), page.text_content('#mountMsg')))
    page.select_option('#fMountX', 'left'); page.select_option('#fMountZ', 'up')
    tab(page, 'level')
    page.click('#extBtn')
    page.wait_for_timeout(400)
    check('WitMotion: chiede entrambe le forme del servizio ffe5', page.evaluate('window.__ble.calls')[0]['optionalServices'] == ['0000ffe5-0000-1000-8000-00805f9a34fb', 0xffe5], page.evaluate('window.__ble.calls')[0]['optionalServices'])
    check('WitMotion: sensore con codici WitMotion → trovati al primo tentativo', page.evaluate('window.__ble.services') == ['0000ffe5-0000-1000-8000-00805f9a34fb'] and page.evaluate('window.__ble.chars') == ['0000ffe4-0000-1000-8000-00805f9a34fb'], (page.evaluate('window.__ble.services'), page.evaluate('window.__ble.chars')))
    # il riferimento del test deve coincidere con l'esempio ufficiale (MDN, BluetoothUUID.canonicalUUID("0x110A"))
    check('riferimento: forma corta → base standard Bluetooth', page.evaluate('window.__canon(0x110a)') == '0000110a-0000-1000-8000-00805f9b34fb')
    # sensore con freccia verso sinistra: riferimento del sensore = [roll, -pitch, z]
    def wit_vec(pitch, roll, op=0.7, orr=-0.4):
        v = evec(pitch, roll, op, orr)
        return [v[1], -v[0], v[2]]
    page.evaluate('window.__startWit(10)')
    set_g(page, wit_vec(0, 0))
    page.wait_for_timeout(1800)
    check('WitMotion a 10 Hz: dati letti', page.text_content('#chipTxt') == 'Sensore esterno', page.text_content('#chipTxt'))
    check('WitMotion + montaggio X→sinistra: beccheggio ~0,7', page.text_content('#pN').startswith('0,7'), page.text_content('#pN'))
    msg = memorize(page, 'Wit')
    check('WitMotion: piano memorizzato a 10 Hz', 'memorizzato' in msg, msg)
    set_g(page, wit_vec(1.2, 1.0))
    page.wait_for_timeout(1800)
    t = lifts(page)
    check('WitMotion + montaggio: stessi cunei', len(t) == 2 and any('Posteriore destra' in x and '10,0' in x for x in t) and any('Posteriore sinistra' in x and '5,0' in x for x in t), t)
    set_g(page, [0, 0, -1])
    page.wait_for_timeout(1500)
    check('sensore capovolto: avviso dedicato', 'capovolto' in page.text_content('#notice'), page.text_content('#notice'))
    set_g(page, wit_vec(0, 0))
    page.wait_for_timeout(500)
    page.evaluate('window.__stopFeed()')
    tab(page, 'setup')
    page.click('#extDisc'); page.wait_for_timeout(300)

    # UUID personalizzati
    page.select_option('#fProfile', 'custom')
    page.click('#advBox summary')
    check('personalizzato: campi UUID visibili', page.is_visible('#fCSvc') and page.is_visible('#fCFmt'))
    tab(page, 'level')
    page.click('#extBtn'); page.wait_for_timeout(300)
    check('personalizzato: UUID mancanti → errore', 'UUID non validi' in page.text_content('#subTxt'), page.text_content('#subTxt'))
    tab(page, 'setup')
    page.fill('#fCSvc', 'FFE0'); page.dispatch_event('#fCSvc', 'change')
    page.fill('#fCChar', '0000ffe1-0000-1000-8000-00805f9b34fb'); page.dispatch_event('#fCChar', 'change')
    page.select_option('#fCFmt', 'i16le')
    page.fill('#fCOff', '2'); page.dispatch_event('#fCOff', 'change')
    page.fill('#fCDiv', '16384'); page.dispatch_event('#fCDiv', 'change')
    page.click('#extConn'); page.wait_for_timeout(400)
    check('personalizzato: servizio ed eventuale caratteristica passati al browser', page.evaluate('window.__ble.calls')[-1]['optionalServices'] == [0xffe0] and page.evaluate('window.__ble.chars')[-1] == '0000ffe1-0000-1000-8000-00805f9b34fb', page.evaluate('window.__ble.calls')[-1])
    page.evaluate('window.__startCustom(25)')
    set_g(page, wit_vec(0, 0))
    tab(page, 'level')
    page.wait_for_timeout(1500)
    check('personalizzato: interi a 16 bit da byte 2, piano “Wit” attivo → in piano', page.text_content('#chipTxt') == 'Sensore esterno' and page.text_content('#bigTxt') == 'In piano', (page.text_content('#chipTxt'), page.text_content('#bigTxt')))
    tab(page, 'setup')
    page.click('#extDisc'); page.wait_for_timeout(300)

    # errori
    page.select_option('#fProfile', 'text')
    page.evaluate('window.__ble.cancel = true')
    tab(page, 'level')
    page.click('#extBtn'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('annullato: nessun errore, messaggio', page.text_content('#extTitle') == 'Non collegato' and page.text_content('#extDetail') == 'Nessun sensore scelto.', page.text_content('#extDetail'))
    page.evaluate('window.__ble.cancel = false; window.__ble.noService = true')
    page.click('#extConn'); page.wait_for_timeout(400)
    check('servizio assente: messaggio chiaro', 'servizio' in page.text_content('#extDetail') and page.get_attribute('#extStat', 'data-state') == 'error', page.text_content('#extDetail'))
    page.evaluate('window.__ble.noService = false; window.__ble.failConnect = true')
    page.click('#extConn'); page.wait_for_timeout(400)
    check('collegamento fallito: messaggio', 'Collegamento non riuscito' in page.text_content('#extDetail'), page.text_content('#extDetail'))
    page.evaluate('window.__ble.failConnect = false')
    check('nessun errore in console (B)', page.errors == [], page.errors)
    page.context.close()

    # ---------- B2. WitMotion: le due forme dei codici Bluetooth ----------
    W_VAR = '0000ffe5-0000-1000-8000-00805f9a34fb'; W_VAR_C = '0000ffe4-0000-1000-8000-00805f9a34fb'
    W_STD = '0000ffe5-0000-1000-8000-00805f9b34fb'; W_STD_C = '0000ffe4-0000-1000-8000-00805f9b34fb'
    for label, only_s, only_c, exp_s, exp_c in [
        ('sensore con codici WitMotion (…9a34fb)', W_VAR, W_VAR_C, [W_VAR], [W_VAR_C]),
        ('sensore con codici standard (…9b34fb)', W_STD, W_STD_C, [W_VAR, 0xffe5], [W_VAR_C, 0xffe4]),
    ]:
        page = new_page(browser)
        tab(page, 'setup')
        page.click('#srcSeg button:nth-child(2)')
        page.select_option('#fProfile', 'witmotion')
        page.evaluate('(a) => { window.__ble.onlyService = a[0]; window.__ble.onlyChar = a[1]; }', [only_s, only_c])
        tab(page, 'level')
        page.click('#extBtn'); page.wait_for_timeout(500)
        check('WitMotion, ' + label + ': collegato', page.get_attribute('#extStat', 'data-state') == 'live', (page.get_attribute('#extStat', 'data-state'), page.text_content('#extDetail')))
        got = (page.evaluate('window.__ble.services'), page.evaluate('window.__ble.chars'))
        check('WitMotion, ' + label + ': codici provati nell’ordine giusto', got == (exp_s, exp_c), got)
        check('nessun errore in console (B2)', page.errors == [], page.errors)
        page.context.close()
    # un sensore che non ha nessuno dei due → messaggio chiaro, non un errore tecnico
    page = new_page(browser)
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(2)')
    page.select_option('#fProfile', 'witmotion')
    page.evaluate("window.__ble.onlyService = '0000aaaa-0000-1000-8000-00805f9b34fb'")
    tab(page, 'level')
    page.click('#extBtn'); page.wait_for_timeout(500)
    check('WitMotion, nessun servizio noto: messaggio chiaro', page.get_attribute('#extStat', 'data-state') == 'error' and 'servizio' in page.text_content('#extDetail'), page.text_content('#extDetail'))
    page.context.close()

    # ---------- C. USB seriale ----------
    page = new_page(browser)
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(3)')
    check('USB: niente profilo personalizzato', page.locator('#fProfile option').count() == 2)
    check('USB: scelta della velocità', page.is_visible('#baudField') and page.input_value('#fBaud') == '115200')
    page.select_option('#fBaud', '57600')
    page.screenshot(path=f'{ROOT}/e5_setup_usb.png', full_page=True)
    tab(page, 'level')
    check('USB: pulsante collega', 'USB' in page.text_content('#extBtn'), page.text_content('#extBtn'))
    page.click('#extBtn'); page.wait_for_timeout(400)
    check('USB: porta aperta alla velocità scelta', page.evaluate('window.__serial.opens') == [{'baudRate': 57600}], page.evaluate('window.__serial.opens'))
    page.evaluate('window.__startSerial(30)')
    set_g(page, evec(0, 0))
    page.wait_for_timeout(1800)
    check('USB: dati letti (testo con spazi)', page.text_content('#chipTxt') == 'Sensore esterno', page.text_content('#chipTxt'))
    page.evaluate('window.__unplug()')
    page.wait_for_timeout(600)
    check('USB: cavo scollegato', page.text_content('#chipTxt') == 'Connessione persa' and page.evaluate('window.__serial.closes') >= 1, page.text_content('#chipTxt'))
    page.context.close()

    # porta già concessa in precedenza: si apre da sola, scegliendo USB e anche dopo il ricaricamento
    page = new_page(browser, 'window.__granted = true;')
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(3)')
    page.wait_for_timeout(500)
    check('USB: porta già concessa, si apre scegliendo USB', len(page.evaluate('window.__serial.opens')) == 1 and page.get_attribute('#extStat', 'data-state') == 'live', page.evaluate('window.__serial.opens'))
    page.reload()
    page.wait_for_timeout(800)
    check('USB: dopo il ricaricamento si riapre da sola', len(page.evaluate('window.__serial.opens')) == 1 and page.get_attribute('#extStat', 'data-state') == 'live', page.evaluate('window.__serial.opens'))
    page.context.close()

    # ---------- D. Browser senza Bluetooth o USB ----------
    page = new_page(browser, 'window.__noBluetooth = true; window.__noSerial = true;')
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(2)')
    tab(page, 'level')
    page.wait_for_timeout(300)
    check('senza Web Bluetooth: banner spiega', page.text_content('#bigTxt') == 'Non disponibile' and 'Bluetooth' in page.text_content('#subTxt'), page.text_content('#subTxt'))
    check('senza Web Bluetooth: nessun pulsante collega', not page.is_visible('#extBtn'))
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(3)')
    tab(page, 'level')
    page.wait_for_timeout(300)
    check('senza Web Serial: banner spiega', 'Chrome 148' in page.text_content('#subTxt'), page.text_content('#subTxt'))
    page.context.close()

    # ---------- E. Aspetto: 360 px, scuro ----------
    page = new_page(browser, w=360, h=740, scheme='dark')
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(2)')
    page.select_option('#fProfile', 'custom')
    page.click('#advBox summary')
    page.screenshot(path=f'{ROOT}/e6_setup_dark_small.png', full_page=True)
    ow = page.evaluate('() => document.documentElement.scrollWidth - document.documentElement.clientWidth')
    check('360 px, scuro, pannello sensore: nessuno scorrimento orizzontale', ow <= 0, ow)
    tab(page, 'level')
    page.evaluate('window.__startText(20)')
    page.click('#extBtn'); page.wait_for_timeout(300)
    page.screenshot(path=f'{ROOT}/e7_level_dark_small.png')
    ow = page.evaluate('() => document.documentElement.scrollWidth - document.documentElement.clientWidth')
    check('360 px, scuro, Livella: nessuno scorrimento orizzontale', ow <= 0, ow)
    page.context.close()
    browser.close()

print('\n' + (str(len(fails)) + ' PROVE FALLITE: ' + '; '.join(fails) if fails else 'Tutte le prove sono passate'))
sys.exit(1 if fails else 0)

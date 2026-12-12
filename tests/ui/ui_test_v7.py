"""Novità della versione 7: un cuneo solo quando una sola ruota è troppo bassa (le altre alla stessa altezza), altrimenti due;
cunei a disposizione 2 o 3 (il 4 non c'è più); con 2 cunei non si sceglie più fra rollio e beccheggio.
Resta quanto della v6: «Impostazioni», modelli di cunei, arrotondamento per eccesso (con tolleranza), copia di sicurezza."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, sys
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()
WB, TR = 330, 170   # passo e carreggiata predefiniti (cm)
CORNER = {'Anteriore sinistra': 'FL', 'Anteriore destra': 'FR', 'Posteriore sinistra': 'RL', 'Posteriore destra': 'RR'}

def after(p, r, shown, tol=0.7):   # 0,7° = tolleranza predefinita dalla V1.3 (prima 0,6°)
    """Quanto resta inclinato il camper (in tolleranze) dopo i cunei mostrati, col modello a sospensioni cedevoli:
    il camper si assesta sulla media delle quattro ruote, quindi un cuneo alto h sotto una ruota lo inclina di h/2 per asse."""
    P, R = WB * d(p), TR * d(r)
    l = {k: 0.0 for k in ('FL', 'FR', 'RL', 'RR')}
    for name, (cm, _) in shown.items(): l[CORNER[name]] = float(cm.replace(',', '.'))
    P2 = P + ((l['FL'] + l['FR']) - (l['RL'] + l['RR'])) / 2
    R2 = R + ((l['FL'] + l['RL']) - (l['FR'] + l['RR'])) / 2
    return max(abs(R2) / (TR * d(tol)), abs(P2) / (WB * d(tol)))

PRE = [('fiamma-level-up', 'Fiamma Level Up', '4 · 7 · 10 cm'),
       ('fiamma-level-up-jumbo', 'Fiamma Level Up Jumbo', '6 · 11 cm'),
       ('fiamma-level-up-premium-s', 'Fiamma Level Up Premium S', '4 · 8 · 12 cm'),
       ('fiamma-level-up-premium', 'Fiamma Level Up Premium', '7 · 13 · 17 cm'),
       ('thule-levelers', 'Thule Levelers', '4,4 · 7,8 · 11,2 cm'),
       ('milenco-quattro-3', 'Milenco Quattro 3', '4 · 9 · 13 · 17,8 cm')]
ONES = lambda page: [b.get_attribute('data-n') for b in page.locator('#wedgeSeg button').all() if b.get_attribute('aria-checked') == 'true']

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- 1. «Impostazioni» al posto di «Misure» ----------
    page = new_page(browser)
    tabs = page.evaluate("() => [...document.querySelectorAll('.tabbar button')].map(b => b.textContent.trim())")   # il maiuscolo è solo stile (CSS)
    check('barra delle schede (V2.1: niente scheda Piani): Livella · Impostazioni', tabs == ['Livella', 'Impostazioni'], tabs)
    check('la scheda si chiama Impostazioni anche per i lettori di schermo', page.get_attribute('#tab-setup', 'aria-label') == 'Impostazioni')
    tab(page, 'setup')
    check('pulsante di ripristino: «Ripristina impostazioni predefinite»', page.text_content('#resetBtn') == 'Ripristina impostazioni predefinite', page.text_content('#resetBtn'))
    check('piè di pagina: versione 2.5', 'versione 2.5' in page.text_content('#tab-setup'))
    check('in nessun testo dell’app resta «Misure»', 'Misure' not in visible_text(page))
    check('ordine dei pannelli (V2.1): Lingua in testa, Piani, Tema, poi come prima: Visualizzazione, Installa come app, Il tuo camper, Cunei, Sensore',
          page.evaluate("() => [...document.querySelectorAll('#tab-setup > .panel h2')].map(h => h.textContent).slice(0, 8)") == ['Lingua · Language', 'Piani', 'Tema', 'Visualizzazione', 'Installa come app', 'Il tuo camper', 'Cunei', 'Sensore'], page.evaluate("() => [...document.querySelectorAll('#tab-setup > .panel h2')].map(h => h.textContent).slice(0, 8)"))
    check('nessun errore in console (schede)', page.errors == [], page.errors)
    page.context.close()
    for w in (360, 320):
        pg = new_page(browser, w, 700)
        r = pg.evaluate("() => [...document.querySelectorAll('.tabbar button')].map(b => [b.textContent.trim(), b.scrollWidth, b.clientWidth, Math.round(b.getBoundingClientRect().width)])")
        check(f'{w}px: «Impostazioni» sta nel suo pulsante senza essere tagliato', all(sw <= cw + 1 for _, sw, cw, _w in r), r)
        check(f'{w}px: la pagina non scorre di lato', pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
        pg.context.close()

    # ---------- 2. Come è rivolto il telefono (V2.1): si sceglie memorizzando il piano, non più in Impostazioni ----------
    page = new_page(browser, planes=False)
    sim(page, 0.0, 0.0)                       # simulazione accesa: senza sensori veri servono dati per poter memorizzare
    check('V2.1: nessuna scelta del verso in Impostazioni né in Livella', page.locator('[data-orient] button').count() == 0 and page.locator('#orientField').count() == 0)
    wizard(page, 'left')
    st = stored(page)
    check('V2.1: il piano memorizzato con «laterale sinistro» ha verso «left» e nome automatico', len(st['planes']) == 1 and st['planes'][0]['orient'] == 'left' and st['planes'][0].get('auto') is True and st['orient'] == 'left', st['planes'])
    tab(page, 'level'); page.click('#ctrlBox summary')
    check('V2.1: in Livella il riepilogo dice «Sinistra» e il selettore mostra il piano', page.text_content('#sumOrient') == 'Sinistra' and 'laterale sinistro' in page.text_content('#planeSeg'), (page.text_content('#sumOrient'), page.text_content('#planeSeg')))
    check('nessun errore in console (orientamento)', page.errors == [], page.errors)
    page.context.close()

    # sensore esterno: il rimando punta a Impostazioni › Sensore
    page = new_page(browser)
    tab(page, 'setup')
    page.click('#srcSeg button:nth-child(2)')   # Bluetooth
    tab(page, 'level'); page.click('#ctrlBox summary')
    check('sensore esterno: in Livella il rimando è a «Impostazioni › Sensore»', 'Impostazioni › Sensore' in page.text_content('#tab-level [data-ext-only]'))
    page.context.close()

    # ---------- 3. Modelli di cunei ----------
    page = new_page(browser)
    tab(page, 'setup')
    opts = page.evaluate("() => [...document.querySelectorAll('#fPreset option')].map(o => [o.value, o.textContent])")
    check('elenco modelli: Personalizzato + i sei modelli (con Jumbo e Premium della v1.1)', [t for _, t in opts] == ['Personalizzato (a mano)', 'Fiamma Level Up', 'Fiamma Level Up Jumbo', 'Fiamma Level Up Premium S', 'Fiamma Level Up Premium', 'Thule Levelers', 'Milenco Quattro 3'], opts)
    check('predefinito: Personalizzato, con gradino 2,5 e altezza max 10 visibili', page.input_value('#fPreset') == 'custom' and page.is_visible('#fStep') and page.input_value('#fStep') == '2,5' and page.input_value('#fMax') == '10' and not page.is_visible('#presetHint'))
    EXP = {   # beccheggio 1,2° (6,91 cm) e rollio 1,0° (2,97 cm): la più bassa è post. destra (9,88 cm in tutto), poi post. sinistra per la differenza (3,94 cm)
        'custom': {'Posteriore destra': ('10,0', '4 gradini'), 'Posteriore sinistra': ('5,0', '2 gradini')},
        'fiamma-level-up': {'Posteriore destra': ('10,0', '3 gradini'), 'Posteriore sinistra': ('4,0', '1 gradino')},
        # Jumbo (6 · 11): con due soli cunei il rollio resterebbe corto di 0,47 cm (e un rialzo in meno conta doppio), quindi con 3 cunei si propone anche il 6 davanti a destra
        'fiamma-level-up-jumbo': {'Anteriore destra': ('6,0', '1 gradino'), 'Posteriore destra': ('11,0', '2 gradini'), 'Posteriore sinistra': ('11,0', '2 gradini')},
        'fiamma-level-up-premium-s': {'Posteriore destra': ('12,0', '3 gradini'), 'Posteriore sinistra': ('4,0', '1 gradino')},
        # Premium (7 · 13 · 17): il primo gradino è grande, resta 0,89 tolleranze (dentro, ma vicino al limite)
        'fiamma-level-up-premium': {'Posteriore destra': ('13,0', '2 gradini'), 'Posteriore sinistra': ('7,0', '1 gradino')},
        'thule-levelers': {'Posteriore destra': ('11,2', '3 gradini'), 'Posteriore sinistra': ('4,4', '1 gradino')},
        'milenco-quattro-3': {'Posteriore destra': ('9,0', '2 gradini'), 'Posteriore sinistra': ('4,0', '1 gradino')},
    }
    assert abs(WB * d(1.2) - 6.911) < 0.005 and abs(TR * d(1.0) - 2.967) < 0.005
    tab(page, 'level'); sim(page, 1.2, 1.0)
    # Con 1,2°/1,0° due consigli valgono quasi lo stesso (punteggio 1,39 contro 1,42): post. sinistra a 5,0 (2 gradini) oppure a 2,5 (1 gradino).
    # Quale esce dipende dal rumore della prima lettura del simulatore, e poi la memoria del consiglio (soglia 0,15) lo tiene: in 40 prove
    # è uscito 5,0 nove volte su dieci e 2,5 una su dieci. Tutti e due lasciano il camper in tolleranza (controllo fisico qui sotto, 0,44 tolleranze
    # per il secondo): è un pareggio vero, non un difetto, e per questo si accettano tutti e due (documentato in PROJECT_STATE.md, §10).
    CUSTOM_OK = [EXP['custom'], {'Posteriore destra': ('10,0', '4 gradini'), 'Posteriore sinistra': ('2,5', '1 gradino')}]
    check('Personalizzato: 10,0 con 5,0 oppure con 2,5 (due ruote dietro, davanti a terra; i due consigli sono quasi alla pari)', rows(page) in CUSTOM_OK, rows(page))
    check('Personalizzato: dopo i cunei il camper resta in tolleranza (modello fisico)', after(1.2, 1.0, rows(page)) <= 1.0, after(1.2, 1.0, rows(page)))
    for pid, name, levels in PRE:
        tab(page, 'setup')
        page.select_option('#fPreset', pid)
        check(f'{name}: salvato', settings(page)['preset'] == pid, settings(page)['preset'])
        check(f'{name}: i campi a mano spariscono e compare l’elenco dei gradini «{levels}»', not page.is_visible('#customWedge') and page.is_visible('#presetHint') and levels in page.text_content('#presetHint'), page.text_content('#presetHint'))
        check(f'{name}: il testo ricorda di verificare con i propri cunei', 'confrontale con i tuoi cunei' in page.text_content('#presetHint'))
        tab(page, 'level'); page.wait_for_timeout(700)
        check(f'{name}: 1,2°/1,0° -> ' + ' · '.join(v[0] for v in EXP[pid].values()), rows(page) == EXP[pid], rows(page))
        a = after(1.2, 1.0, rows(page))
        check(f'{name}: dopo i cunei il camper resta in tolleranza (modello fisico, {a:.2f} tolleranze)', a <= 1.0, a)
    # oltre il cuneo
    sim(page, 3.0, 0.0)
    for pid, name, top, over in [('fiamma-level-up', 'Fiamma Level Up', '10', True), ('fiamma-level-up-jumbo', 'Fiamma Level Up Jumbo', '11', True), ('fiamma-level-up-premium-s', 'Fiamma Level Up Premium S', '12', True), ('thule-levelers', 'Thule Levelers', '11,2', True), ('milenco-quattro-3', 'Milenco Quattro 3', '17,8', False)]:
        tab(page, 'setup'); page.select_option('#fPreset', pid); tab(page, 'level'); page.wait_for_timeout(2600)
        r = rows(page); n = notice(page)
        if over:
            # V2.1: prima era «oltre il cuneo» (13,4 cm per entrare in ±0,7°) con l’avviso. Ora i cunei al gradino più alto portano entro ±2°
            # (tolleranza del sonno): arancione «Piano sconsigliato», le due ruote dietro all'ultimo gradino e quanti cm mancano (13,3 − il massimo).
            miss = 13.27 - float(top.replace(',', '.'))
            ok = (set(r) == {'Posteriore sinistra', 'Posteriore destra'} and all(v[0] == {'10': '10,0', '11': '11,0', '12': '12,0'}.get(top, top) for v in r.values())
                  and all(abs(float(v[1].split('+')[1].split(' ')[0].replace(',', '.')) - miss) <= 0.15 and v[1].endswith('cm mancano') for v in r.values()))
            check(f'{name}: beccheggio 3° (V2.1) = arancione «Piano sconsigliato», due ruote dietro all’ultimo gradino ({top} cm) e «+{miss:.1f} cm mancano» (±0,1)'.replace('.', ',').replace('V2,1', 'V2.1'),
                  ok and page.text_content('#bigTxt') == 'Piano sconsigliato' and page.get_attribute('#banner', 'data-state') == 'warn', (r, page.text_content('#bigTxt')))
            check(f'{name}: con i cunei mostrati il camper resta entro ±2° (modello fisico)', after(3.0, 0.0, r, tol=2.0) <= 1.0, after(3.0, 0.0, r, tol=2.0))
        else:
            check(f'{name}: beccheggio 3° (17,3 cm) = 17,8 cm al quarto gradino, nessun avviso di troppo', r['Posteriore destra'] == ('17,8', '4 gradini') and 'Serve più di' not in n, (r, n))
    # Premium (7 · 13 · 17): 17 è l’ultimo gradino, ma due cunei da 17 bastano per 3° (17,3 cm): non c’è nessun «oltre il cuneo»
    tab(page, 'setup'); page.select_option('#fPreset', 'fiamma-level-up-premium'); tab(page, 'level'); page.wait_for_timeout(700)
    r = rows(page); n = notice(page)
    check('Fiamma Level Up Premium: beccheggio 3° (17,3 cm) = due cunei da 17,0 (terzo gradino), nessun avviso di troppo',
          r == {'Posteriore destra': ('17,0', '3 gradini'), 'Posteriore sinistra': ('17,0', '3 gradini')} and 'Serve più di' not in n, (r, n))
    check('Fiamma Level Up Premium: a 3° dopo i cunei il camper resta in tolleranza (modello fisico)', after(3.0, 0.0, r) <= 1.0, after(3.0, 0.0, r))
    # dopo il riavvio resta il modello scelto
    tab(page, 'setup'); page.select_option('#fPreset', 'thule-levelers')
    page.reload(); page.wait_for_timeout(600)
    tab(page, 'setup')
    check('dopo il riavvio resta Thule Levelers (e i campi a mano restano nascosti)', page.input_value('#fPreset') == 'thule-levelers' and not page.is_visible('#customWedge') and '4,4 · 7,8 · 11,2 cm' in page.text_content('#presetHint'))
    page.select_option('#fPreset', 'custom')
    check('di nuovo Personalizzato: gradino 2,5 e altezza max 10 al loro posto', page.is_visible('#customWedge') and page.input_value('#fStep') == '2,5' and page.input_value('#fMax') == '10' and not page.is_visible('#presetHint'))
    page.fill('#fStep', '3'); page.dispatch_event('#fStep', 'change'); page.fill('#fMax', '12'); page.dispatch_event('#fMax', 'change')
    page.select_option('#fPreset', 'milenco-quattro-3'); page.select_option('#fPreset', 'custom')
    check('i valori scritti a mano sopravvivono a un cambio di modello', page.input_value('#fStep') == '3' and page.input_value('#fMax') == '12' and settings(page)['step'] == 3 and settings(page)['maxLift'] == 12)
    check('nessun errore in console (modelli)', page.errors == [], page.errors)
    page.context.close()

    # dati salvati rovinati o delle versioni precedenti
    for label, bad, want in [
        ('modello «constructor»', {'preset': 'constructor', 'wedges': 3}, ('custom', 3)),
        ('modello «__proto__» e cunei scritti come testo «2»', {'preset': '__proto__', 'wedges': '2'}, ('custom', 2)),
        ('numero di cunei 7', {'preset': 'thule-levelers', 'wedges': 7}, ('thule-levelers', 3)),
        ('modello numerico e cunei nulli', {'preset': 5, 'wedges': None}, ('custom', 3)),
        ('impostazioni della versione 5 (senza le voci nuove)', {'wheelbase': 340, 'track': 175, 'step': 2.5, 'maxLift': 10, 'tol': 0.6}, ('custom', 3)),
        ('impostazioni della versione 6 con 4 cunei', {'preset': 'fiamma-level-up', 'wedges': 4, 'axis2': 'roll'}, ('fiamma-level-up', 3)),
        ('impostazioni della versione 6 con 2 cunei e asse beccheggio', {'wedges': 2, 'axis2': 'pitch'}, ('custom', 2)),
    ]:
        pg = new_page(browser, settings=bad)
        tab(pg, 'setup')
        got = (pg.input_value('#fPreset'), ONES(pg))
        check(f'dati rovinati o vecchi ({label}): l’app parte con valori validi', got == (want[0], [str(want[1])]) and pg.errors == [], (got, pg.errors))
        pg.context.close()

    # ---------- 4. Quanti cunei hai: 2 o 3, e un cuneo solo quando basta ----------
    page = new_page(browser)
    tab(page, 'setup')
    segs = page.evaluate("() => [...document.querySelectorAll('#wedgeSeg button')].map(b => [b.textContent, b.getAttribute('aria-checked')])")
    check('«Cunei che hai»: solo 2 e 3, predefinito 3 (il 4 non c’è più)', segs == [['2cunei', 'false'], ['3cunei', 'true']], segs)
    check('niente più «Con 2 cunei correggi» (scelta rollio/beccheggio tolta) e nessun «4 cunei» in tutta l’app', page.locator('#axisField').count() == 0 and page.locator('#axisSeg').count() == 0 and 'Con 2 cunei correggi' not in visible_text(page) and '4 cunei' not in visible_text(page) and 'Rollio' not in page.text_content('#wedgePanel'))
    txt = page.text_content('#wedgePanel')
    check('il pannello spiega: un cuneo solo quando una ruota sola è troppo bassa, altrimenti due', 'un cuneo solo quando una ruota sola è troppo bassa' in txt and 'altrimenti due' in txt and 'Il terzo cuneo serve solo se i tuoi gradini sono molto distanziati' in txt, txt[:260])
    check('il pannello dice come funziona l’arrotondamento per eccesso e il caso in cui si scende di un gradino', 'per eccesso' in txt and 'Scende di un gradino solo se' in txt and 'mai uno insufficiente' not in txt)
    page.screenshot(path=f'{ROOT}/v7_wedge_3.png')
    tab(page, 'level'); sim(page, 1.2, 1.0)
    r3 = rows(page)
    check('3 cunei, 1,2° e 1,0°: bastano due ruote (post. destra 10,0 · post. sinistra 5,0 oppure 2,5: pareggio, vedi sopra)', r3 in CUSTOM_OK and page.text_content('#bigTxt') == 'Solleva 2 ruote' and 'Post. destra' in page.text_content('#subTxt') and 'Post. sinistra' in page.text_content('#subTxt'), (r3, page.text_content('#bigTxt'), page.text_content('#subTxt')))
    check('3 cunei: nessun avviso di residuo (non c’è più «Resta il beccheggio»)', notice(page) == '' and 'Resta il' not in visible_text(page), notice(page))
    check('non è in piano (la livella non è verde)', page.get_attribute('#rig', 'data-state') == 'lift' and page.get_attribute('#banner', 'data-state') == 'lift')
    page.screenshot(path=f'{ROOT}/v7_level_2ruote.png')
    tab(page, 'setup'); page.click('#wedgeSeg button:nth-child(1)')   # 2 cunei
    check('2 cunei: salvato, nessuna scelta dell’asse', settings(page)['wedges'] == 2 and ONES(page) == ['2'] and page.locator('#axisField').count() == 0 and 'axis2' not in settings(page), settings(page))
    page.screenshot(path=f'{ROOT}/v7_wedge_2.png')
    tab(page, 'level'); page.wait_for_timeout(1000)
    check('2 cunei, 1,2° e 1,0°: stesso tipo di consiglio di prima (uno dei due consigli alla pari) — corregge tutti e due gli assi, non uno solo', rows(page) in CUSTOM_OK and after(1.2, 1.0, rows(page)) <= 1.0, rows(page))
    # una ruota sola troppo bassa (le altre alla stessa altezza) -> UN cuneo solo, sotto quella ruota
    for wedges in (2, 3):
        tab(page, 'setup'); page.click(f'#wedgeSeg button:nth-child({wedges - 1})')
        tab(page, 'level')
        for (pp, rr, name, short) in [(0.8, 1.6, 'Posteriore destra', 'Post. destra'), (-0.8, 1.6, 'Anteriore destra', 'Ant. destra'),
                                      (0.8, -1.6, 'Posteriore sinistra', 'Post. sinistra'), (-0.8, -1.6, 'Anteriore sinistra', 'Ant. sinistra')]:
            sim(page, pp, rr)
            r = rows(page); ws = page.evaluate("() => ['FL','FR','RL','RR'].map(k => document.getElementById('ws-' + k).textContent)")
            check(f'{wedges} cunei, una ruota sola bassa ({short}): un cuneo solo da 10,0 cm, «Solleva 1 ruota · Basta un cuneo»', r == {name: ('10,0', '4 gradini')} and page.text_content('#bigTxt') == 'Solleva 1 ruota' and page.text_content('#subTxt') == 'Basta un cuneo: ' + short, (r, page.text_content('#bigTxt'), page.text_content('#subTxt')))
            check(f'{wedges} cunei ({short}): le altre tre ruote «resta a terra» e il camper torna in tolleranza', ws.count('resta a terra') == 3 and after(pp, rr, r) <= 1.0, (ws, after(pp, rr, r)))
        if wedges == 3: page.screenshot(path=f'{ROOT}/v7_level_1cuneo.png')
    # la buca: una ruota sola in una buca di 5 cm e di 7,5 cm (le altre a terra): un cuneo da 5 e da 7,5 cm
    # (prima un punto lontano dal piano: passando di qui la media delle letture non attraversa il verde. Dal verde si esce solo oltre 1,25 volte la tolleranza:
    #  con il predefinito 0,7° è 0,875°, e il rollio di questa buca è 0,8°, quindi se la media passasse dal verde l'app lo terrebbe verde)
    sim(page, 3.0, 3.0, 700)
    sim(page, 0.4, 0.8)
    r = rows(page)
    check('buca di circa 5 cm sotto post. destra (P 2,3 · R 2,4 cm): un cuneo da 5,0 cm sotto quella ruota', r == {'Posteriore destra': ('5,0', '2 gradini')} and after(0.4, 0.8, r) <= 1.0, (r, after(0.4, 0.8, r)))
    sim(page, 0.7, 1.3)
    r = rows(page)
    check('buca di circa 7,5 cm (P 4,0 · R 3,9 cm): un cuneo da 7,5 cm; il gradino sopra (10) farebbe passare oltre', r == {'Posteriore destra': ('7,5', '3 gradini')} and after(0.7, 1.3, r) <= 1.0, (r, after(0.7, 1.3, r)))
    # due ruote da sollevare quando il camper non è in diagonale
    sim(page, 0.0, -1.5)
    r = rows(page)
    check('solo rollio (sinistra più bassa): le due ruote di sinistra, alte uguali (5,0 cm) — niente avvisi', set(r) == {'Anteriore sinistra', 'Posteriore sinistra'} and r['Anteriore sinistra'] == r['Posteriore sinistra'] == ('5,0', '2 gradini') and notice(page) == '', (r, notice(page)))
    sim(page, 3.0, 0.0)
    r = rows(page)
    # V2.1: prima «oltre il cuneo» con l’avviso; ora con i cunei da 10 cm si arriva entro ±2°: arancione, ultimo gradino e i cm che mancano
    # 2.5: nel giro completo la media della bolla a volte non è ancora ferma a 3,0°: si accetta anche +3,4 cm (un millimetro)
    check('solo beccheggio forte (V2.1): due ruote dietro all’ultimo gradino con «+3,3 cm mancano», arancione «Piano sconsigliato»',
          set(r) == {'Posteriore sinistra', 'Posteriore destra'} and all(v in (('10,0', '4 gradini · +3,3 cm mancano'), ('10,0', '4 gradini · +3,4 cm mancano')) for v in r.values()) and page.text_content('#bigTxt') == 'Piano sconsigliato' and after(3.0, 0.0, r, tol=2.0) <= 1.0, (r, page.text_content('#bigTxt')))
    sim(page, 2.1, 4.0)
    r = rows(page)
    # V2.1: una ruota in una buca di 24 cm. Prima: un cuneo solo «oltre il cuneo». Ora l’app cerca la tolleranza più stretta raggiungibile con i cunei
    # (qui circa ±1,7°), mostra i cunei per quella e i cm che mancano alla ruota più bassa
    sub = page.text_content('#subTxt')
    check('buca troppo profonda (24 cm) (V2.1): arancione, «Con i cunei arrivi solo a ±…°», post. destra all’ultimo gradino con i cm che mancano, entro ±2°',
          page.text_content('#bigTxt') == 'Piano sconsigliato' and sub.startswith('Con i cunei arrivi solo a ±') and 'Post. destra' in sub and r.get('Posteriore destra', ('', ''))[0] == '10,0' and 'cm mancano' in r['Posteriore destra'][1] and after(2.1, 4.0, r, tol=2.0) <= 1.0, (r, sub))
    sim(page, 6.0, 0.0)
    # V2.1: rosso, neanche ±2° con i cunei: nessuna misura, solo il messaggio
    check('beccheggio 6° (V2.1): rosso «Non è possibile mettere in piano», nessuna ruota', page.text_content('#bigTxt') == 'Non è possibile mettere in piano' and page.get_attribute('#banner', 'data-state') == 'stop' and rows(page) == {}, (page.text_content('#bigTxt'), rows(page)))
    sim(page, 0.0, 0.0)
    check('tutto a posto: «In piano» e livella verde, nessun cuneo', page.text_content('#bigTxt') == 'In piano' and page.get_attribute('#rig', 'data-state') == 'level' and not page.is_visible('#notice') and rows(page) == {}, (page.text_content('#bigTxt'), notice(page)))
    # dopo il riavvio
    page.reload(); page.wait_for_timeout(600); tab(page, 'setup')
    check('dopo il riavvio: 3 cunei (era l’ultima scelta)', ONES(page) == ['3'], ONES(page))
    tab(page, 'setup'); page.click('#wedgeSeg button:nth-child(1)')
    page.reload(); page.wait_for_timeout(600); tab(page, 'setup')
    check('dopo il riavvio: 2 cunei', ONES(page) == ['2'] and settings(page)['wedges'] == 2)
    # con un modello: Thule + 2 cunei, beccheggio puro
    page.select_option('#fPreset', 'thule-levelers')
    tab(page, 'level'); sim(page, 1.2, 0.0)
    r = rows(page)
    check('Thule + 2 cunei, solo beccheggio 1,2°: le due ruote dietro a 7,8 cm', r == {'Posteriore destra': ('7,8', '2 gradini'), 'Posteriore sinistra': ('7,8', '2 gradini')}, r)
    check('nessun errore in console (cunei)', page.errors == [], page.errors)
    page.context.close()

    # il terzo cuneo, quando i gradini sono molto distanziati (Milenco): 3 ruote con 3 cunei, 2 con 2
    # (V1.6, alla seconda passata della serie: il caso era 0,7° · 3,1°, ma con 2 cunei sta sul confine fra due piani quasi pari, cuneo posteriore destro
    #  da 13,0 o da 17,8 cm: il punteggio differisce di soli 0,05, meno del rumore del sensore finto, e l'app tiene il piano di prima se è quasi buono
    #  quanto il nuovo, quindi usciva l'uno o l'altro; succede uguale con i calcoli della V1.5 e il controllo è fallito una volta su due passate.
    #  Ora il caso è 0,6° · 3,0°, dove il piano è uno solo (in 2000 prove di calcolo con rumore e in 2000 percorsi con la storia: sempre quello atteso);
    #  il confine si prova a parte, qui sotto, accettando tutti e due i piani.)
    for wedges, want in [(3, {'Posteriore destra': ('13,0', '3 gradini'), 'Anteriore destra': ('9,0', '2 gradini'), 'Posteriore sinistra': ('4,0', '1 gradino')}),
                         (2, {'Posteriore destra': ('13,0', '3 gradini'), 'Anteriore destra': ('4,0', '1 gradino')})]:
        page = new_page(browser, settings={'preset': 'milenco-quattro-3', 'wedges': wedges})
        tab(page, 'level'); sim(page, 0.6, 3.0)
        r = rows(page)
        check(f'Milenco con {wedges} cunei, rollio forte e un po’ di beccheggio (0,6° · 3,0°): {len(want)} ruote, la più bassa (post. destra) col cuneo più alto', r == want and page.text_content('#bigTxt') == f'Solleva {len(want)} ruote', (r, page.text_content('#bigTxt')))
        if wedges == 3: a3 = after(0.6, 3.0, r)
        else: a2 = after(0.6, 3.0, r)
        page.context.close()
    check(f'...il terzo cuneo avvicina di più al piano ({a3:.2f} tolleranze contro {a2:.2f}) e in tutti e due i casi si resta in tolleranza', a3 < a2 <= 1.0, (a3, a2))
    # il confine: 2 cunei, 0,7° · 3,1° (beccheggio uguale alla tolleranza): due piani quasi pari, vanno bene tutti e due
    page = new_page(browser, settings={'preset': 'milenco-quattro-3', 'wedges': 2})
    tab(page, 'level'); sim(page, 0.7, 3.1)
    r = rows(page)
    PLAN_A = {'Posteriore destra': ('13,0', '3 gradini'), 'Anteriore destra': ('4,0', '1 gradino')}
    PLAN_B = {'Posteriore destra': ('17,8', '4 gradini'), 'Anteriore destra': ('4,0', '1 gradino')}
    check('Milenco con 2 cunei sul confine fra due piani quasi pari (0,7° · 3,1°): o post. destra 13,0 cm o 17,8 cm, sempre con ant. destra 4,0 cm, «Solleva 2 ruote», e si resta in tolleranza',
          r in (PLAN_A, PLAN_B) and page.text_content('#bigTxt') == 'Solleva 2 ruote' and after(0.7, 3.1, r) <= 1.0, (r, page.text_content('#bigTxt'), after(0.7, 3.1, r)))
    page.context.close()

    # ---------- 5. Arrotondamento per eccesso con le impostazioni di partenza e con la rampa continua ----------
    page = new_page(browser)
    tab(page, 'level'); sim(page, 1.0, 0.0)
    r = rows(page)
    check('gradino 2,5: beccheggio 1,0° = 5,76 cm -> 7,5 cm (3 gradini), non 5,0', r == {'Posteriore destra': ('7,5', '3 gradini'), 'Posteriore sinistra': ('7,5', '3 gradini')}, r)
    tab(page, 'setup'); page.fill('#fStep', '0'); page.dispatch_event('#fStep', 'change')
    tab(page, 'level'); page.wait_for_timeout(800)
    r = rows(page)
    check('rampa continua: 5,76 cm -> 5,8 cm per eccesso (non 5,7)', r == {'Posteriore destra': ('5,8', 'rampa continua'), 'Posteriore sinistra': ('5,8', 'rampa continua')}, r)
    sim(page, 0.8, 1.6)
    r = rows(page)
    # Il piano esatto chiederebbe R+P = 9,35 cm (9,4 arrotondato). Ma in rampa continua l'app prova anche «due volte il lato più pesante»,
    # 2·R = 9,49 cm: arrotondato dà 9,5 e non lascia nulla di scoperto (con 9,4 mancherebbero 0,03 cm), quindi vince. 2·R sta a un soffio
    # dal limite di 9,5 e il rumore del simulatore (circa 0,003 cm) lo scavalca ogni tanto: il valore mostrato è 9,5 oppure 9,6
    # (24 prove: 9,4 ×1, 9,5 ×15, 9,6 ×8). Un decimo di centimetro: fisicamente irrilevante, ma il controllo deve accettarlo.
    check('rampa continua, una ruota sola bassa (P 4,6 · R 4,7 cm): un cuneo solo, intorno a 9,4–9,6 cm', len(r) == 1 and 'Posteriore destra' in r and 9.3 <= float(r['Posteriore destra'][0].replace(',', '.')) <= 9.7 and r['Posteriore destra'][1] == 'rampa continua' and page.text_content('#bigTxt') == 'Solleva 1 ruota', r)
    page.context.close()

    # ---------- 6. Copia di sicurezza e ripristino ----------
    page = new_page(browser, settings={'preset': 'milenco-quattro-3', 'wedges': 2})
    tab(page, 'setup'); page.click('#tab-setup details summary')
    bk = json.loads(page.input_value('#bkOut'))
    check('copia di sicurezza: contiene modello e numero di cunei, senza più la scelta dell’asse', (bk['settings']['preset'], bk['settings']['wedges']) == ('milenco-quattro-3', 2) and 'axis2' not in bk['settings'], bk['settings'])
    old5 = dict(bk); old5['settings'] = {k: v for k, v in bk['settings'].items() if k not in ('preset', 'wedges')}
    page.fill('#bkIn', json.dumps(old5)); page.click('#bkImport'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('copia della versione 5 (senza le voci nuove): tornano i valori di partenza (Personalizzato, 3 cunei)', (page.input_value('#fPreset'), settings(page)['wedges']) == ('custom', 3) and page.is_visible('#customWedge') and ONES(page) == ['3'], (page.input_value('#fPreset'), settings(page)))
    old6 = dict(bk); old6['settings'] = {**bk['settings'], 'wedges': 4, 'axis2': 'pitch'}
    tab(page, 'setup'); page.fill('#bkIn', json.dumps(old6)); page.click('#bkImport'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('copia della versione 6 (4 cunei, asse beccheggio): diventa 3 cunei e l’asse sparisce dalle impostazioni salvate', page.input_value('#fPreset') == 'milenco-quattro-3' and ONES(page) == ['3'] and settings(page)['wedges'] == 3 and 'axis2' not in settings(page), settings(page))
    tab(page, 'setup'); page.fill('#bkIn', json.dumps(bk)); page.click('#bkImport'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('copia con le voci nuove: modello e cunei tornano come erano', page.input_value('#fPreset') == 'milenco-quattro-3' and ONES(page) == ['2'] and settings(page)['wedges'] == 2 and 'Gradini: 4 · 9 · 13 · 17,8 cm' in page.text_content('#presetHint'))
    page.click('#resetBtn'); page.click('#resetBtn'); page.wait_for_timeout(300)
    check('«Ripristina impostazioni predefinite»: Personalizzato e 3 cunei', page.input_value('#fPreset') == 'custom' and settings(page)['wedges'] == 3 and ONES(page) == ['3'] and page.is_visible('#customWedge') and page.input_value('#fStep') == '2,5', (page.input_value('#fPreset'), settings(page)))
    check('nessun errore in console (copie)', page.errors == [], page.errors)
    page.context.close()

    # ---------- 7. Aspetto del pannello Cunei: telefono stretto, tema scuro, niente scorrimento di lato ----------
    for (w, h, scheme) in [(360, 740, 'light'), (320, 640, 'light'), (412, 915, 'dark')]:
        pg = new_page(browser, w, h, scheme=scheme, settings={'wedges': 2, 'preset': 'fiamma-level-up-premium-s'})
        tab(pg, 'setup')
        pg.evaluate("document.querySelector('#wedgePanel').scrollIntoView({block: 'start'})")
        pg.wait_for_timeout(200)
        m = pg.evaluate("""() => { const P = document.querySelector('#wedgePanel').getBoundingClientRect(); const bad = [];
          document.querySelectorAll('#wedgePanel *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && (r.left < P.left - 1 || r.right > P.right + 1)) bad.push(e.tagName + '#' + e.id); });
          const bt = [...document.querySelectorAll('#wedgeSeg button')].map(b => Math.round(b.getBoundingClientRect().height));
          return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, bad, bt, n: bt.length, sel: document.querySelector('#fPreset').getBoundingClientRect().height }; }""")
        check(f'{w}px {scheme}: pannello Cunei senza scorrimento di lato e senza elementi fuori dal pannello', m['sw'] <= m['cw'] and m['bad'] == [], m)
        check(f'{w}px {scheme}: due pulsanti (2 · 3) alti almeno 44 px, menu del modello almeno 44 px', m['n'] == 2 and min(m['bt']) >= 44 and m['sel'] >= 44, m)
        pg.screenshot(path=f'{ROOT}/v7_wedge_{w}_{scheme}.png')
        check(f'{w}px {scheme}: nessun errore in console', pg.errors == [], pg.errors)
        pg.context.close()
    browser.close()

check.done()

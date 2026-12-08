"""Percorsi comuni dei test nel browser (Playwright). Non serve cambiare nulla: tutto è relativo a questa cartella.

Variabile d'ambiente facoltativa:
  CHROME_PATH   percorso di Chrome o Chromium da usare; se manca, Playwright usa il suo Chromium.
Schermate e file temporanei dei test vanno in tests/ui/_out/ (la cartella viene creata da sola).
"""
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.abspath(os.path.join(_HERE, '..', '..'))
REL_DIR = os.path.join(REPO_DIR, 'release')                      # il pacchetto PWA (7 file)
OFFICIAL_HTML = os.path.join(REPO_DIR, 'DonkeyLevel_V2.0.html')  # il file ufficiale della versione 2.0 (stabile)
UI_OUT = os.path.join(_HERE, '_out')
os.makedirs(UI_OUT, exist_ok=True)
LAUNCH = {'executable_path': os.environ['CHROME_PATH']} if os.environ.get('CHROME_PATH') else {}


def theme_script(theme):
    """Per ctx.add_init_script(...). Dalla V1.5 il tema dell'app NON segue più quello del telefono (il color_scheme di Playwright): si sceglie
    in Impostazioni e si salva. Senza questo script le prove che chiedono il «chiaro» girerebbero in scuro (e nessuno se ne accorgerebbe).
    Lo script non scrive niente nel salvataggio: a ogni lettura del salvataggio dell'app (e solo di quello) aggiunge il tema voluto
    ('dark' o 'light') a quello che c'è, senza toccare il resto. Scrivere subito, all'apertura della pagina, avrebbe perso una corsa:
    la memoria locale di Chrome non sempre vede una scrittura appena fatta dalla pagina di prima (una volta su 15 circa), e il salvataggio
    che la prova aveva preparato sarebbe stato sostituito. Leggere più tardi, quando l'app parte, non ha questo problema.
    Se nel salvataggio c'è qualcosa di rovinato (non è un oggetto JSON, o «settings» non è un oggetto) lo lascia com'è: alcune prove lo vogliono così."""
    import json as _json
    return ("(() => { try { const K = 'camper-in-piano.v1', want = %s, orig = Storage.prototype.getItem;"
            " Storage.prototype.getItem = function (k) { const v = orig.apply(this, arguments); if (k !== K) return v;"
            " try { let o = {};"
            " if (v !== null) { o = JSON.parse(v); if (!o || typeof o !== 'object' || Array.isArray(o)) return v; }"
            " if (o.settings !== undefined && (!o.settings || typeof o.settings !== 'object' || Array.isArray(o.settings))) return v;"
            " o.settings = Object.assign({}, o.settings, { theme: want }); return JSON.stringify(o); } catch (e) { return v; } };"
            " } catch (e) { /* senza memoria locale */ } })();" % _json.dumps(theme))

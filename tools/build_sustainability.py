#!/usr/bin/env python3
"""Build baerekraft.html and en/sustainability.html from
tools/sustainability-template.html (the fish-school page).

The numbers baked in here are only the fallback: the page loads /metrics.json,
which de-fal-phoniq01 writes every night (tools/metrics/). Text that is not in
metrics.json (sound types, the climate model, start dates) lives in DATA below.

    python3 -I tools/build_sustainability.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'tools', 'sustainability-template.html')
METRICS = os.path.join(ROOT, 'metrics.json')

DATA = {
    'updated': '2026-12-11T11:00:00Z',
    'lyttetimer': 5348, 'lyttetimer_siden': '2026-07-27', 'torr_ukjent_timer': 692,
    'lok24': 1, 'merder': 4, 'merder_mal': 50,
    'foringstimer': 277, 'foringsdager': 138,
    'fisk_telt': 370, 'fisk_telt_siden': '2026-10', 'velferd_scoret': 0,
    'foringsstopp_foreslatt': 61, 'fartoy_hendelser': 81,
    'for_spart_malt_t': 0,
    'eget_co2_kg': 4,
    'modell': {'for_per_lokalitetsar_t': 2330, 'spart_pct': [1, 2], 'for_spart_t': [23, 47],
               'co2e_spart_t': [61, 123], 'kg_co2e_per_kg_for': 2.64},
}
SOUNDS = {
    'nb': ['fôring', 'fôringsanlegg', 'hopp', 'sprenging', 'skip', 'høytrykkspyling', 'fôrflåte', 'delfiner'],
    'en': ['feeding', 'feeding system', 'jumping', 'blasting', 'ships', 'pressure washing', 'feed barge', 'dolphins'],
}

LANGS = {
    'nb': dict(out='baerekraft.html', path='/baerekraft', home='/', locale='nb-NO',
               title='Bærekraft hos Phoniq',
               desc='Bærekraft i tall, oppdatert hver natt: lyttetimer i sjøen, fôringstimer, fisk telt for lus, vårt eget klimaavtrykk og det som ikke virker ennå.'),
    'en': dict(out='en/sustainability.html', path='/en/sustainability', home='/en/', locale='en-GB',
               title='Sustainability at Phoniq',
               desc='Sustainability in numbers, updated every night: listening hours at sea, feeding hours, fish counted for lice, our own climate footprint and what does not work yet.'),
}

# Norwegian text in the template -> English. Every key must occur.
EN = [
    ('aria-label="Skjermer"', 'aria-label="Screens"'),
    ('data-t="Vi lytter nå"', 'data-t="We are listening"'),
    ('>Lyttetimer i sjøen<', '>Listening hours at sea<'),
    ('>Vi lytter nå.<', '>We are listening.<'),
    ('<small>timer</small>', '<small>hours</small>'),
    ('live · teller mens stasjonen lytter', 'live · counting while the station listens'),
    ('data-t="Merder"', 'data-t="Pens"'),
    ('>Merder<', '>Pens<'),
    ('</span> av <span data-c="merder_mal">', '</span> of <span data-c="merder_mal">'),
    ('>merder lyttet på i 2026<', '>pens listened to in 2026<'),
    ('aria-label="4 av 50 merder, mål 50 i 2027"', 'aria-label="4 of 50 pens, target 50 in 2027"'),
    ('>mål 2027: 50<', '>target 2027: 50<'),
    ('data-t="Hva vi hører"', 'data-t="What we hear"'),
    ('>Hva vi hører<', '>What we hear<'),
    ('>fôringstimer<', '>feeding hours<'),
    ('>over <span data-c="foringsdager">0</span> dager<', '>over <span data-c="foringsdager">0</span> days<'),
    ('>lyder vi kjenner igjen<', '>sounds we recognise<'),
    ('data-t="Fisk"', 'data-t="Fish"'),
    ('<p class="eb rv">Fisk</p>', '<p class="eb rv">Fish</p>'),
    ('>fisk telt for lus<', '>fish counted for lice<'),
    ('>siden oktober 2026<', '>since October 2026<'),
    ('data-t="Klima"', 'data-t="Climate"'),
    ('<p class="eb rv">Klima</p>', '<p class="eb rv">Climate</p>'),
    ('>vårt eget avtrykk (estimert)<', '>our own footprint (estimated)<'),
    ('>spart per lokalitet per år med Phoniq (estimert)<', '>saved per site per year with Phoniq (estimated)<'),
    ('data-t="Det som ikke virker ennå"', 'data-t="What does not work yet"'),
    ('>Avvik<', '>Shortfalls<'),
    ('>Det som ikke virker ennå.<', '>What does not work yet.<'),
    ("} av ${nf(DATA.fisk_telt)}`,'fisk velferdsscoret'", "} of ${nf(DATA.fisk_telt)}`,'fish welfare-scored'"),
    ("'fôr spart målt',' vi mangler fôr i kg'", "'feed saved, measured',' we lack feed in kg'"),
    ("'timer tørr eller ukjent'", "'hours dry or unknown'"),
    ("'fôringsstopp foreslått',' ukjent hvor mange som ble fulgt'", "'feeding stops proposed',' unknown how many were followed'"),
    ("`Oppdatert ${ud.toLocaleDateString('nb-NO'", "`Updated ${ud.toLocaleDateString('en-GB'"),
    ("} kl. ${ud.toLocaleTimeString('nb-NO'", "} at ${ud.toLocaleTimeString('en-GB'"),
    ('. Metode: Ocean Impact Navigator.`', '. Method: Ocean Impact Navigator.`'),
]


# The front page's header, taken from the built page so the two never drift.
# Its CSS variables are resolved here: this page does not load phoniq.css.
VARS = {'--muted': '#b9cec3', '--line-strong': '#6b8d7e', '--r': '4px', '--r-sm': '3px',
        '--ui': "'Plus Jakarta Sans', system-ui, sans-serif", '--text': '#e6f1ea',
        '--accent': '#b4d9c7', '--accent-ink': '#082e22', '--pad': 'max(8vw, 20px)'}
HOME = {'nb': 'index.html', 'en': 'en/index.html'}


def header(lang):
    import re
    s = open(os.path.join(ROOT, HOME[lang]), encoding='utf-8').read()
    h = re.search(r'<header.*?</header>', s, re.S).group(0)
    for k, v in VARS.items():
        h = h.replace('var(%s)' % k, v)
    assert 'var(--' not in h, 'unresolved variable in header'
    home = LANGS[lang]['home']
    h = h.replace('href="#', 'href="%s#' % home)
    # language switch points at this page in each language
    h = h.replace('href="/" hreflang="nb"', 'href="/baerekraft" hreflang="nb"')
    h = h.replace('href="/en/" hreflang="en"', 'href="/en/sustainability" hreflang="en"')
    h = h.replace('<a class="btn sm" ', '<a style="display: inline-flex; align-items: center; min-height: 38px; padding: 7px 14px; border: 1px solid #6b8d7e; border-radius: 4px; font-weight: 600; font-size: 14px; white-space: nowrap;" ')
    h = h.replace('style="color: #e6f1ea;"', '')
    # this page is current in the menu
    me = 'href="%s" style="color: #b9cec3;' % LANGS[lang]['path']
    assert me in h, 'no menu item for this page'
    h = h.replace(me, 'href="%s" aria-current="page" style="color: #e6f1ea;' % LANGS[lang]['path'])
    return '<div class="site">' + h + '</div>'


def page(lang):
    L = LANGS[lang]
    s = open(TPL, encoding='utf-8').read()
    data = dict(DATA, lydtyper=len(SOUNDS[lang]), lydtype_navn=SOUNDS[lang])
    if os.path.exists(METRICS):  # newest nightly numbers as the baked-in fallback
        data.update(json.load(open(METRICS, encoding='utf-8')))
    if lang == 'en':
        for a, b in EN:
            assert a in s, 'not in template: ' + a
            s = s.replace(a, b)
    for k in ('lang', 'title', 'desc', 'path', 'home', 'locale'):
        s = s.replace('{{%s}}' % k, lang if k == 'lang' else L[k])
    s = s.replace('{{header}}', header(lang))
    s = s.replace('{{data}}', json.dumps(data, ensure_ascii=False))
    assert '{{' not in s.split('<script>')[0], 'unfilled placeholder'
    out = os.path.join(ROOT, L['out'])
    open(out, 'w', encoding='utf-8').write(s)
    return out


def main():
    import add_head
    outs = [page(l) for l in LANGS]
    add_head.main(outs)
    return outs


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    for f in main():
        print(f)

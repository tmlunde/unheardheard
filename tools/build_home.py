#!/usr/bin/env python3
"""Build the static home pages from one template and one copy file.

    python3 -I tools/build_home.py            -> index.html (nb) and en/index.html (en)

Sources:
  tools/home-template.html   page markup (Design Component template syntax:
                             {{ holes }}, <sc-if>, <sc-for>), extracted from the old bundle
  tools/home-copy.json       all text, nb and en
The behaviour lives in assets/js/home.js; styles in assets/css/.
Edit the copy or the template, then rerun this script and commit the output.
"""
import sys, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://phoniq.no'
TPL = open(os.path.join(ROOT, 'tools/home-template.html'), encoding='utf-8').read()
DATA = json.load(open(os.path.join(ROOT, 'tools/home-copy.json'), encoding='utf-8'))
COND_IMG = ['cond-feeding', 'cond-morke', 'cond-motlys', 'cond-grumset', 'cond-surface', 'cond-vessel']

LANGS = {
    'nb': {'path': '/', 'out': 'index.html', 'title': 'Phoniq · Lyttende havbruk',
           'desc': 'Phoniq utvikler autonom fôring for laks og ørret: mikrofoner over og under vann hører når fisken er mett, kamera bekrefter. Nytt: Ylda for lusetelling.',
           'og_locale': 'nb_NO', 'about': '/om', 'sust': '/baerekraft', 'product': 'Phoniq lyttestasjon', 'category': 'Akustisk overvåking for havbruk',
           'md': {'more': 'Mer', 'film': 'Film', 'links': 'Lenker', 'home': 'Forsiden (HTML)',
                  'other': ('English', '/en/index.md')}},
    'en': {'path': '/en/', 'out': 'en/index.html', 'title': 'Phoniq · Listening aquaculture',
           'desc': 'Phoniq is developing autonomous feeding for salmon and trout: microphones above and below the water hear when the fish are full. New: Ylda, lice counting.',
           'og_locale': 'en_GB', 'about': '/en/about', 'sust': '/en/sustainability', 'product': 'Phoniq listening station', 'category': 'Acoustic monitoring for aquaculture',
           'md': {'more': 'More', 'film': 'Film', 'links': 'Links', 'home': 'Home page (HTML)',
                  'other': ('Norsk', '/index.md')}},
}


def once(src, old, new):
    assert src.count(old) == 1, (src.count(old), old[:80])
    return src.replace(old, new)


def prepare(tpl):
    """Turn the state-driven parts of the template into static hooks for home.js / CSS."""
    # Responsive two-column switch was JS (innerWidth >= 900); now CSS custom properties.
    for hole, var in [('condCols', 'cond-cols'), ('blockH', 'block-h'), ('mOrder', 'm-order'), ('mTop', 'm-top'),
                      ('mPad', 'm-pad'), ('imgH', 'img-h'), ('soundH', 'sound-h')]:
        tpl = tpl.replace('{{ %s }}' % hole, 'var(--pq-%s)' % var)
    # Logo: bundle id -> extracted file.
    tpl = re.sub(r'<img src="[0-9a-f-]{36}" alt="Phoniq"', '<img src="/assets/phoniq-logo.svg" alt="Phoniq"', tpl)
    # Banner close.
    tpl = once(tpl, 'sc-camel-on-click="{{ hideBar }}"', 'data-pq="close-bar" type="button"')
    tpl = once(tpl, '<sc-if value="{{ showBar }}" hint-placeholder-val="{{ true }}">\n    <div ',
               '<sc-if value="{{ showBar }}" hint-placeholder-val="{{ true }}">\n    <div data-pq="bar" ')
    # Hero video: only the Vimeo branch is used; it gets a hook for the focus pulse.
    tpl = re.sub(r'\s*<sc-if value="\{\{ hasVideo \}\}".*?</sc-if>', '', tpl, flags=re.S)
    tpl = once(tpl, '<iframe src="{{ vimeoSrc }}"', '<iframe data-pq="hero-video" src="{{ vimeoSrc }}"')
    # Language switch: buttons become links to the two static pages, same look.
    link_fix = 'display: block; '  # the old <button>s computed to display:block, height 27px
    for lang, key in (('nb', 'setNb'), ('en', 'setEn')):
        m = re.search(r'<button sc-camel-on-click="\{\{ %s \}\}" style="([^"]*)">(\w+)</button>' % key, tpl)
        tpl = tpl.replace(m.group(0), '<a href="%s" hreflang="%s" lang="%s"{{ %sCurrent }} style="%s%s">%s</a>' % (
            LANGS[lang]['path'], lang, lang, lang, link_fix, m.group(1), m.group(2)))
    # Headline word: rendered statically, animated by home.js.
    tpl = once(tpl, '{{ wordEl }}', '<span data-pq="word" style="font-style: italic; display: inline-block;">{{ wordHtml }}</span>')
    # Conditions: hooks for the scroll-spy.
    tpl = once(tpl, 'sc-camel-on-click="{{ c.go }}" ', '')
    tpl = once(tpl, '{{ q.aHtml }}', '{{ q.html }}')
    tpl = once(tpl, '<div role="img"', '<div data-pq="cimg" role="img"')
    tpl = once(tpl, '{{ pingEl }}', '{{ pingHtml }}')
    tpl = once(tpl, '<span>{{ curN }}</span>', '<span data-pq="curN">{{ curN }}</span>')
    tpl = once(tpl, '<span>{{ curBig }}</span>', '<span data-pq="curBig">{{ curBig }}</span>')
    tpl = once(tpl, '<span style="color: var(--accent);">{{ soundStatus }}</span>',
               '<span data-pq="status" style="color: var(--accent);">{{ soundStatus }}</span>')
    assert 'sc-camel' not in tpl and ' ref="' not in tpl
    return tpl


def lookup(ctx, path):
    v = ctx
    for k in path.split('.'):
        v = v[k] if isinstance(v, dict) else getattr(v, k)
    return v


def fill(tpl, ctx):
    def hole(m):
        v = lookup(ctx, m.group(1))
        if isinstance(v, Raw):
            return str(v)
        return html.escape(str(v), quote=True)
    return re.sub(r'\{\{\s*([\w.$]+)\s*\}\}', hole, tpl)


class Raw(str):
    pass


def render(tpl, ctx):
    def sc_for(m):
        items = lookup(ctx, m.group(1))
        return ''.join(fill(m.group(3), dict(ctx, **{m.group(2): it, '$index': i})) for i, it in enumerate(items))
    tpl = re.sub(r'<sc-for list="\{\{ ([\w.]+) \}\}" as="(\w+)"[^>]*>(.*?)</sc-for>', sc_for, tpl, flags=re.S)

    def sc_if(m):
        return m.group(2) if lookup(ctx, m.group(1)) else ''
    tpl = re.sub(r'<sc-if value="\{\{ (\w+) \}\}"[^>]*>(.*?)</sc-if>', sc_if, tpl, flags=re.S)
    assert '<sc-' not in tpl
    return fill(tpl, ctx)


LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')


def link_html(text):
    """FAQ answers carry [text](href) links; render them as <a>."""
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(html.escape(text[pos:m.start()]))
        out.append('<a href="%s" style="color: var(--accent); text-decoration: underline; text-underline-offset: 3px;">%s</a>' % (html.escape(m.group(2), quote=True),
                                                                         html.escape(m.group(1))))
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return Raw(''.join(out))


def link_text(text):
    """Plain text: link text, or the address itself for mailto links."""
    return LINK.sub(lambda m: m.group(2)[7:] if m.group(2).startswith('mailto:') else m.group(1), text)


def part_name(part):
    """'EDGE AI' -> 'edge AI', 'HYDROPHONE' -> 'hydrophone'."""
    return part.lower().replace(' ai', ' AI')


def link_abs(text):
    return LINK.sub(lambda m: '[%s](%s)' % (m.group(1), SITE + m.group(2) if m.group(2).startswith('/') else m.group(2)), text)


def word_html(word):
    span = ('<span style="display: inline-block; white-space: pre; transform: translate3d(0, 0.0000em, 0); '
            'opacity: 1; filter: none;">%s</span>')
    return Raw(''.join(span % html.escape(ch) for ch in word))


PING = Raw('<div data-pq="ping" style="position: absolute; inset: 0; pointer-events: none;">' + ''.join(
    '<span style="position: absolute; left: 50%%; top: 50%%; width: 140%%; aspect-ratio: 1; border-radius: 50%%; '
    'border: 1px solid var(--accent); opacity: 0; transform: translate(-50%%, -50%%) scale(0.05); '
    'animation: pqPing 2400ms cubic-bezier(.15,.6,.3,1) %dms forwards;"></span>' % (k * 320) for k in range(3)) + '</div>')


def context(lang):
    t = DATA['copy'][lang]
    on, off = ('var(--accent)', 'var(--accent-ink)'), ('transparent', 'var(--muted)')
    visible = {'o': 1, 'f': 'blur(0px)', 'y': '0px'}  # hidden-until-seen is applied by CSS only when JS runs
    conds = []
    for i, c in enumerate(t['conds']):
        a = i == 0
        conds.append(dict(c, bg='url("/assets/img/%s.jpg")' % COND_IMG[i], pos=DATA['condPos'][i],
                          sc=1.06 if a else 1.12, bl=0 if a else 10, o=1 if a else 0, n='%02d / 06' % (i + 1),
                          rail='var(--accent)' if a else 'var(--line)', tc='var(--text)' if a else 'var(--faint)',
                          bc='var(--muted)' if a else 'var(--faint)', nc='var(--accent)' if a else 'var(--faint)'))
    vimeo = 'https://player.vimeo.com/video/1237757811?background=1&autoplay=1&loop=1&muted=1&dnt=1'
    return {
        'aboutHref': LANGS[lang]['about'],
        'homeHref': LANGS[lang]['path'],
        'sustHref': LANGS[lang]['sust'],
        't': dict(t, faq=[dict(q, html=link_html(q['a'])) for q in t['faq']], speciesCodHtml=link_html(t['speciesCod'])), 'wordHtml': word_html(t['words'][0]), 'pingHtml': PING,
        'fh': visible, 'fg': {'s': 1},
        'steps': [dict(s, d=250 + i * 550, **visible) for i, s in enumerate(t['steps'])],
        'fCircle': True, 'fHatch': False, 'fWave': False, 'fPanel': False,
        'conds': conds, 'curN': '01 / 06', 'curBig': t['conds'][0]['big'].upper(), 'soundStatus': t['listening'],
        'videoFilter': 'blur(6px) saturate(0.85)', 'videoTransition': 'filter 1800ms cubic-bezier(.4,0,.2,1)',
        'hasVimeo': True, 'vimeoSrc': vimeo, 'showBar': True,
        'nbBg': (on if lang == 'nb' else off)[0], 'nbFg': (on if lang == 'nb' else off)[1],
        'enBg': (on if lang == 'en' else off)[0], 'enFg': (on if lang == 'en' else off)[1],
        'nbCurrent': Raw(' aria-current="page"' if lang == 'nb' else ''),
        'enCurrent': Raw(' aria-current="page"' if lang == 'en' else ''),
    }


def organization(desc):
    """schema.org Organization for Phoniq AS; build_about.py uses it too."""
    return {
        '@context': 'https://schema.org', '@type': 'Organization', '@id': SITE + '/#org',
        'name': 'Phoniq AS', 'alternateName': 'Phoniq', 'url': SITE + '/', 'logo': SITE + '/assets/phoniq-logo.svg',
        'description': desc, 'taxID': '937389086', 'foundingDate': '2026',
        'foundingLocation': {'@type': 'Place', 'name': 'Bergen, Norway'},
        'identifier': {'@type': 'PropertyValue', 'propertyID': 'Organisasjonsnummer', 'value': '937 389 086'},
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Hunstadsvingen 11C', 'postalCode': '5053',
                    'addressLocality': 'Bergen', 'addressCountry': 'NO'},
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'email': 'skage@phoniq.no',
                         'availableLanguage': ['nb', 'en']},
        'sameAs': ['https://app.phoniq.no', 'https://map.phoniq.no', 'https://iq.phoniq.no'],
    }


def head(lang):
    L, t = LANGS[lang], DATA['copy'][lang]
    url = SITE + L['path']
    org = organization(L['desc'])
    site = {'@context': 'https://schema.org', '@type': 'WebSite', 'url': url, 'name': 'Phoniq',
            'inLanguage': lang, 'publisher': {'@id': SITE + '/#org'}}
    products = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Product', '@id': SITE + '/#listening-station', 'name': L['product'],
         'description': '%s %s' % (t['feedLead'], t['prodLead']), 'url': url + '#product',
         'category': L['category'], 'brand': {'@id': SITE + '/#org'}, 'manufacturer': {'@id': SITE + '/#org'},
         'additionalProperty': [{'@type': 'PropertyValue', 'name': part_name(p['part'])[0].upper() + part_name(p['part'])[1:], 'value': p['title']}
                                for p in t['parts']]},
        {'@type': 'SoftwareApplication', '@id': SITE + '/ylda#app', 'name': 'Ylda', 'url': SITE + '/ylda',
         'description': link_text(next(q['a'] for q in t['faq'] if '(/ylda)' in q['a'])).rsplit('. ', 1)[0] + '.',
         'applicationCategory': 'BusinessApplication', 'operatingSystem': 'iOS, Android',
         'publisher': {'@id': SITE + '/#org'}},
    ]}
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': lang,
           'mainEntity': [{'@type': 'Question', 'name': q['q'],
                           'acceptedAnswer': {'@type': 'Answer', 'text': link_text(q['a'])}} for q in t['faq']]}
    e = lambda s: html.escape(s, quote=True)
    fonts = ['spectral-300-latin.woff2', 'spectral-300-italic-latin.woff2', 'plus-jakarta-sans-400-latin.woff2']
    return '\n'.join([
        '<!DOCTYPE html>',
        '<html lang="%s">' % lang,
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>%s</title>' % e(L['title']),
        '<meta name="description" content="%s">' % e(L['desc']),
        '<link rel="canonical" href="%s">' % url,
        '<link rel="alternate" hreflang="nb" href="%s/">' % SITE,
        '<link rel="alternate" hreflang="en" href="%s/en/">' % SITE,
        '<link rel="alternate" hreflang="x-default" href="%s/">' % SITE,
        '<link rel="alternate" type="text/markdown" href="%s">' % (url + 'index.md'),
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Phoniq">',
        '<meta property="og:locale" content="%s">' % L['og_locale'],
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:title" content="%s">' % e(L['title']),
        '<meta property="og:description" content="%s">' % e(L['desc']),
        '<meta property="og:image" content="%s/assets/img/cond-vessel.jpg">' % SITE,
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#04150f">',
        ''.join('<link rel="preload" href="/assets/fonts/%s" as="font" type="font/woff2" crossorigin>\n' % f for f in fonts).rstrip(),
        '<link rel="stylesheet" href="/assets/css/fonts.css">',
        '<link rel="stylesheet" href="/assets/css/home.css">',
        '<link rel="stylesheet" href="/assets/css/phoniq.css">',
        '<script>document.documentElement.classList.add("js")</script>',
        '<script src="/assets/js/home.js" defer></script>',
        '<script type="application/ld+json">%s</script>' % json.dumps(org, ensure_ascii=False),
        '<script type="application/ld+json">%s</script>' % json.dumps(site, ensure_ascii=False),
        '<script type="application/ld+json">%s</script>' % json.dumps(products, ensure_ascii=False),
        '<script type="application/ld+json">%s</script>' % json.dumps(faq, ensure_ascii=False),
        '</head>',
    ])


def markdown(lang):
    """The same page as Markdown, for agents: /index.md and /en/index.md."""
    L, t = LANGS[lang], DATA['copy'][lang]
    m = L['md']
    out = ['# Phoniq: %s %s %s' % (t['pre1'], t['pre2'], t['words'][0]) + ' ' + t['post'], '',
           '> %s' % L['desc'], '', t['lead'], '',
           '## %s' % t['feedTitle'], '', t['feedLead'], '']
    out += ['%s. **%s: %s.** %s' % (int(s['n']), s['verb'], s['title'], s['body']) for s in t['steps']] + ['']
    out += ['## %s: %s' % (t['speciesLabel'], t['speciesTitle']), '', t['speciesLead'], '', t['speciesCodev'], '', link_text(t['speciesCod']), '']
    out += ['## %s' % t['condTitle'], '', t['condLead'], '']
    out += ['- **%s:** %s' % (c['big'], c['body']) for c in t['conds']] + ['']
    out += ['## %s' % t['filmTitle'], '', '%s https://vimeo.com/%s' % (t['filmLead'], t['filmL']), '']
    out += ['## %s' % t['prodTitle'], '', t['prodLead'], '']
    out += ['- **%s (%s):** %s' % (p['title'], part_name(p['part']), p['body']) for p in t['parts']] + ['']
    out += ['## %s' % t['faqLabel'], '']
    for q in t['faq']:
        out += ['### %s' % q['q'], '', link_abs(q['a']), '']
    out += ['## %s' % m['links'], '',
            '- [%s](%s%s)' % (m['home'], SITE, L['path']),
            '- [%s](%s%s)' % (m['other'][0], SITE, m['other'][1]),
            '- [Ylda](%s/ylda)' % SITE,
            '- [%s](%s%s)' % (t['footAbout'], SITE, L['about']),
            '- [%s](%s%s)' % (t['footSust'], SITE, L['sust']),
            '- [White papers](%s/Whitepapers/)' % SITE,
            '- [Phoniq Insight](https://iq.phoniq.no) · [%s](https://iq.phoniq.no/katalog/)' % t['footCatalog'],
            '- [%s](https://map.phoniq.no)' % t['navMap'],
            '- [%s](%s/personvern)' % (t['footPrivacy'], SITE),
            '- %s: [skage@phoniq.no](mailto:skage@phoniq.no)' % t['footContact'],
            '', 'Phoniq AS · %s 937 389 086' % t['orgNr'], '']
    path = os.path.join(ROOT, os.path.dirname(L['out']), 'index.md')
    open(path, 'w', encoding='utf-8').write('\n'.join(out))
    print('%-14s %6d bytes' % (os.path.relpath(path, ROOT), os.path.getsize(path)))


def build(lang):
    t = DATA['copy'][lang]
    body = render(prepare(TPL), context(lang))
    body = body.replace('<x-dc>', '').replace('</x-dc>', '').strip()
    # Strings home.js needs at runtime, per language.
    runtime = {'words': t['words'], 'listening': t['listening'], 'vessel': t['vessel'],
               'conds': [c['big'] for c in t['conds']]}
    page = '%s\n<body>\n<div id="dc-root"><div class="sc-host">%s</div></div>\n' \
           '<script type="application/json" id="pq-copy">%s</script>\n</body>\n</html>\n' % (
               head(lang), body, json.dumps(runtime, ensure_ascii=False))
    out = os.path.join(ROOT, LANGS[lang]['out'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    print('%-14s %6d bytes' % (LANGS[lang]['out'], len(page.encode('utf-8'))))


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    for lang in LANGS:
        build(lang)
        markdown(lang)
    import build_about
    build_about.main()
    import add_head
    add_head.main()

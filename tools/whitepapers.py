#!/usr/bin/env python3
"""Make the white papers in Whitepapers/ indexable, and build Whitepapers/index.html.

    python3 -I tools/whitepapers.py

Idempotent: rerun after editing a paper. For each paper it
  * signs it Phoniq (it was published as UnheardHeard),
  * writes description, canonical, Open Graph and schema.org TechArticle into
    <head> between <!-- seo:start --> and <!-- seo:end -->,
  * adds a slim link bar back to phoniq.no and the paper list after <body>.
The paper text is otherwise left as written.
"""
import sys, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'Whitepapers')
SITE = 'https://phoniq.no'
ORDER = ['whitepaper-salmon-acoustics.html', 'whitepaper-cod-acoustics.html', 'whitepaper-hab-early-warning.html',
         'whitepaper-acoustic-monitoring.html', 'whitepaper.html']
TOPIC = {'whitepaper-salmon-acoustics.html': 'Salmon', 'whitepaper-cod-acoustics.html': 'Cod',
         'whitepaper-hab-early-warning.html': 'Fjord health', 'whitepaper-acoustic-monitoring.html': 'Fjord health',
         'whitepaper.html': 'Industry'}
e = lambda s: html.escape(s, quote=True)
text = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()

ORG = {'@type': 'Organization', 'name': 'Phoniq AS', 'url': SITE + '/', 'logo': SITE + '/assets/phoniq-logo.svg'}

BAR = ('<!-- seo:bar --><nav aria-label="Phoniq" style="display:flex;gap:8px;align-items:center;max-width:900px;'
       'margin:0 auto;padding:14px 20px;font:500 14px/1.4 system-ui,-apple-system,sans-serif;color:#4d6b5b">'
       '<a href="/" style="color:#14493a;text-decoration:none;font-weight:600">Phoniq</a><span aria-hidden="true">/</span>'
       '<a href="/Whitepapers/" style="color:#14493a;text-decoration:none">White papers</a></nav><!-- /seo:bar -->')


def first_sentence(s, limit=158):
    s = text(s)
    m = re.match(r'(.+?[.!?])(\s|$)', s)
    s = m.group(1) if m else s
    return s if len(s) <= limit else s[:limit - 1].rsplit(' ', 1)[0] + '…'


def paper(fn):
    p = os.path.join(DIR, fn)
    s = open(p, encoding='utf-8').read()
    # 1. Phoniq, not UnheardHeard (the product's earlier name).
    s = s.replace('UnheardHeard', 'Phoniq')
    # 2. facts from the paper itself
    h1 = text(re.search(r'<div class="header">.*?<h1>(.*?)</h1>', s, re.S).group(1))
    sub = text(re.search(r'<div class="subtitle">(.*?)</div>', s, re.S).group(1))
    summ = re.search(r'<div class="executive-summary">.*?<p>(.*?)</p>', s, re.S).group(1)
    title = text(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    url = SITE + '/Whitepapers/' + fn
    desc = sub.rstrip('.') + '. ' + first_sentence(summ, 240)
    ld = {'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': h1, 'alternativeHeadline': sub,
          'description': desc, 'url': url, 'mainEntityOfPage': url, 'inLanguage': 'en', 'datePublished': '2025',
          'author': ORG, 'publisher': ORG, 'isPartOf': {'@type': 'CollectionPage', 'url': SITE + '/Whitepapers/'}}
    block = '\n'.join([
        '<!-- seo:start -->',
        '<meta name="description" content="%s">' % e(desc),
        '<link rel="canonical" href="%s">' % url,
        '<meta property="og:type" content="article">',
        '<meta property="og:site_name" content="Phoniq">',
        '<meta property="og:title" content="%s">' % e(title),
        '<meta property="og:description" content="%s">' % e(desc),
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%s/assets/img/cond-vessel.jpg">' % SITE,
        '<meta name="author" content="Phoniq AS">',
        '<link rel="icon" href="/assets/favicon-32x32.png" sizes="32x32">',
        '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False),
        '<!-- seo:end -->'])
    s = re.sub(r'\n?<!-- seo:start -->.*?<!-- seo:end -->', '', s, flags=re.S)
    s = s.replace('</head>', block + '\n</head>', 1)
    s = re.sub(r'<!-- seo:bar -->.*?<!-- /seo:bar -->\n?', '', s, flags=re.S)
    s = re.sub(r'(<body[^>]*>)', r'\1\n' + BAR, s, count=1)
    open(p, 'w', encoding='utf-8').write(s)
    return {'file': fn, 'title': h1, 'sub': sub, 'desc': first_sentence(summ, 240), 'url': url, 'topic': TOPIC.get(fn, '')}


def index(papers):
    items = ''.join(
        '<article style="padding: 32px 0; border-bottom: 1px solid var(--line); display: flex; flex-wrap: wrap; gap: 12px 48px;">'
        '<span class="label" style="flex: 0 0 140px; color: var(--accent); padding-top: 6px;">%s</span>'
        '<div style="flex: 1 1 480px; display: flex; flex-direction: column; gap: 10px;">'
        '<h2 style="margin: 0; font-family: var(--serif); font-weight: 400; font-size: 28px; line-height: 1.2;"><a href="/Whitepapers/%s" style="color: var(--text);">%s</a></h2>'
        '<p style="margin: 0; font-family: var(--serif); font-style: italic; font-size: 18px; color: var(--muted);">%s</p>'
        '<p style="margin: 0; font-size: 16px; line-height: 1.6; color: var(--muted); max-width: 68ch;">%s</p>'
        '<a href="/Whitepapers/%s" style="font-weight: 600; font-size: 15px;">Read the paper →</a></div></article>'
        % (e(p['topic']), e(p['file']), e(p['title']), e(p['sub']), e(p['desc']), e(p['file'])) for p in papers)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Phoniq white papers',
          'url': SITE + '/Whitepapers/', 'inLanguage': 'en', 'publisher': ORG,
          'mainEntity': {'@type': 'ItemList', 'itemListElement': [
              {'@type': 'ListItem', 'position': i + 1, 'url': p['url'], 'name': p['title']} for i, p in enumerate(papers)]}}
    desc = 'Technical white papers from Phoniq on passive acoustic monitoring in salmon and cod farming, fjord health and harmful algal blooms.'
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>White papers · Phoniq</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/Whitepapers/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Phoniq">
<meta property="og:title" content="White papers · Phoniq">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/Whitepapers/">
<meta property="og:image" content="{SITE}/assets/img/cond-vessel.jpg">
<link rel="icon" href="/assets/favicon-32x32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,300;0,400;0,500;1,300;1,400&amp;family=Plus+Jakarta+Sans:wght@400;500;600&amp;display=swap">
<link rel="stylesheet" href="/assets/ylda/phoniq.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>a{{color:var(--accent)}}a:hover{{color:var(--accent-hover)}}</style>
</head>
<body>
<div data-theme="paper" style="min-height: 100vh; background: var(--bg); color: var(--text); font-family: var(--ui);">
  <header data-theme="deep" style="background: var(--bg); border-bottom: 1px solid var(--line);">
    <div style="max-width: 1280px; margin: 0 auto; padding: 16px var(--pad); box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; gap: 12px 16px; flex-wrap: wrap;">
      <a href="/" style="display: flex;"><img src="/assets/ylda/phoniq-logo.svg" alt="Phoniq" style="height: 32px; width: auto; display: block;"></a>
      <nav aria-label="Main" style="display: flex; align-items: center; gap: 4px; flex-wrap: wrap;">
        <a href="/en/" style="color: var(--muted); font-size: 14px; padding: 12px;">Phoniq</a>
        <a href="https://iq.phoniq.no/katalog/" style="color: var(--muted); font-size: 14px; padding: 12px;">Aquaculture directory</a>
        <a href="/ylda" style="color: var(--muted); font-size: 14px; padding: 12px;">Ylda</a>
      </nav>
    </div>
  </header>
  <main style="padding: 88px var(--pad) 96px;">
    <div style="max-width: 1080px; margin: 0 auto;">
      <span class="label" style="color: var(--accent);">Research</span>
      <h1 style="margin: 16px 0 20px; font-family: var(--serif); font-weight: 300; font-size: clamp(40px, 5.5vw, 72px); line-height: 1.04; letter-spacing: -0.03em;">White papers</h1>
      <p style="margin: 0 0 40px; font-size: 19px; line-height: 1.6; color: var(--muted); max-width: 60ch;">{e(desc)}</p>
      <div style="border-top: 1px solid var(--line-strong);">{items}</div>
    </div>
  </main>
  <footer data-theme="deep" style="background: var(--bg); padding: 32px var(--pad);">
    <div style="max-width: 1280px; margin: 0 auto; display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; font-size: 13px; color: var(--faint);">
      <span>Phoniq AS</span>
      <a href="/personvern" style="color: var(--faint);">Personvern</a>
      <span>Org.nr. 937 389 086</span>
    </div>
  </footer>
</div>
</body>
</html>
'''
    open(os.path.join(DIR, 'index.html'), 'w', encoding='utf-8').write(page)


if __name__ == '__main__':
    papers = [paper(fn) for fn in ORDER]
    index(papers)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import add_tracking
    add_tracking.main()
    for p in papers:
        print('%-40s %s' % (p['file'], p['title']))

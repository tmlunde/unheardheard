#!/usr/bin/env python3
"""Build the About pages from tools/about-copy.json:

    python3 -I tools/build_about.py      -> om.html (nb, /om) and en/about.html (en, /en/about)

build_home.py runs this too. Same fonts and colours as the home page.
"""
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home import ROOT, SITE, organization  # noqa: E402

COPY = json.load(open(os.path.join(ROOT, 'tools/about-copy.json'), encoding='utf-8'))
e = lambda s: html.escape(s, quote=True)

STYLE = '''
  body { margin: 0; background: var(--bg); color: var(--text); font-family: var(--ui); }
  a { color: inherit; }
  .wrap { max-width: 1280px; margin: 0 auto; padding: 0 var(--pad); box-sizing: border-box; }
  .top { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 24px; padding-bottom: 24px; }
  .top nav { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; justify-content: flex-end; }
  .top nav a { color: var(--muted); font-size: 14px; padding: 10px 12px; text-decoration: none; }
  .top nav a.lang { font: 600 12px var(--ui); letter-spacing: 0.06em; border: 1px solid var(--line-strong); border-radius: var(--r); padding: 6px 10px; }
  section { padding-top: 96px; padding-bottom: 96px; border-top: 1px solid var(--line); }
  section.hero { border-top: 0; padding-top: 72px; background: var(--canvas); }
  h1, h2 { font-family: var(--serif); font-weight: 300; margin: 0; text-wrap: balance; }
  h1 { font-size: clamp(42px, 6vw, 88px); line-height: 1.06; letter-spacing: -0.03em; max-width: 16ch; }
  h2 { font-size: clamp(32px, 4vw, 52px); line-height: 1.1; letter-spacing: -0.015em; }
  .hero .lead { font-size: clamp(18px, 1.6vw, 21px); line-height: 1.55; color: var(--text); opacity: 0.88; max-width: 52ch; margin: 28px 0 0; }
  .label { color: var(--accent); display: block; margin-bottom: 18px; }
  .split { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 32px 72px; align-items: start; }
  ol.story { list-style: none; margin: 0; padding: 0; border-left: 1px solid var(--line-strong); }
  ol.story li { position: relative; padding: 0 0 36px 28px; }
  ol.story li:last-child { padding-bottom: 0; }
  ol.story li::before { content: ""; position: absolute; left: -4px; top: 6px; width: 7px; height: 7px; border-radius: 50%; background: var(--accent); }
  ol.story li:last-child::before { background: var(--pulse, #e63926); }
  .when { font: 500 12px var(--mono); letter-spacing: 0.06em; text-transform: uppercase; color: var(--faint); }
  ol.story h3 { margin: 6px 0 6px; font-size: 19px; font-weight: 500; }
  ol.story p, .body { margin: 0; font-size: 16px; line-height: 1.6; color: var(--muted); max-width: 58ch; text-wrap: pretty; }
  .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr)); gap: 1px; background: var(--line); border: 1px solid var(--line); border-radius: var(--r-lg); overflow: hidden; margin-top: 56px; }
  .stats div { background: var(--surface); padding: 32px 28px; display: flex; flex-direction: column; gap: 8px; }
  .stats b { font-family: var(--serif); font-weight: 300; font-size: clamp(40px, 4.4vw, 60px); line-height: 1; letter-spacing: -0.02em; color: var(--accent); }
  .stats span { font-size: 15px; line-height: 1.5; color: var(--muted); }
  .ahead { font-family: var(--serif); font-size: clamp(20px, 2vw, 26px); line-height: 1.5; color: var(--text); max-width: 46ch; margin: 0; text-wrap: pretty; }
  dl { margin: 0; display: grid; grid-template-columns: auto 1fr; gap: 10px 24px; font-size: 16px; }
  dt { color: var(--faint); }
  dd { margin: 0; color: var(--text); }
  dd a { color: var(--accent); text-underline-offset: 3px; }
  .more { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 28px; font-size: 15px; }
  .more a { color: var(--accent); text-underline-offset: 3px; }
  .team-img { width: 100%; height: auto; aspect-ratio: 1600 / 457; object-fit: cover; border-radius: var(--r-lg); border: 1px solid var(--line); display: block; margin: 40px 0 48px; filter: grayscale(1); }
  @media (max-width: 700px) { .team-img { aspect-ratio: 2 / 1; } }
  .people { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 40px 72px; }
  .person { border-top: 1px solid var(--line-strong); padding-top: 20px; }
  .role { font: 500 12px var(--mono); letter-spacing: 0.06em; text-transform: uppercase; color: var(--accent); }
  .person h3 { font-family: var(--serif); font-weight: 300; font-size: clamp(28px, 2.6vw, 36px); margin: 8px 0 12px; letter-spacing: -0.01em; }
  .person ul { list-style: none; margin: 18px 0 0; padding: 0; border-top: 1px solid var(--line); }
  .person li { padding: 10px 0; border-bottom: 1px solid var(--line); font-size: 14px; line-height: 1.5; color: var(--muted); }
  .note { margin: 40px 0 0; font-size: 16px; line-height: 1.6; color: var(--muted); max-width: 70ch; }
  .values { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 1px; background: var(--line); border: 1px solid var(--line); border-radius: var(--r-lg); overflow: hidden; margin-top: 48px; }
  .values div { background: var(--surface); padding: 32px 28px; }
  .values h3 { font-family: var(--serif); font-weight: 300; font-size: 26px; margin: 0 0 10px; }
  .values p { margin: 0; font-size: 15px; line-height: 1.6; color: var(--muted); }
  ul.promises { margin: 32px 0 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 12px 40px; }
  ul.promises li { font-size: 15px; line-height: 1.55; color: var(--text); padding-left: 18px; position: relative; }
  ul.promises li::before { content: ""; position: absolute; left: 0; top: 0.6em; width: 6px; height: 6px; border-radius: 50%; background: var(--accent); }
  footer { border-top: 1px solid var(--line); padding: 32px 0; font-size: 13px; color: var(--faint); }
  footer .wrap { display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
'''


def page(lang):
    c = COPY[lang]
    url = SITE + c['path']
    nb, en = SITE + COPY['nb']['path'], SITE + COPY['en']['path']
    about = {'@context': 'https://schema.org', '@type': 'AboutPage', '@id': url + '#page', 'url': url,
             'name': c['title'], 'description': c['desc'], 'inLanguage': lang, 'about': {'@id': SITE + '/#org'}}
    people = [{'@type': 'Person', 'name': m['name'], 'jobTitle': m['role'], 'worksFor': {'@id': SITE + '/#org'}}
              for m in c['team']]
    about['mainEntity'] = {'@id': SITE + '/#org'}
    about['mentions'] = people
    team = ''.join('<div class="person"><span class="role">%s</span><h3>%s</h3><p class="body">%s</p><ul>%s</ul></div>' % (
        e(m['role']), e(m['name']), e(m['body']), ''.join('<li>%s</li>' % e(f) for f in m['facts'])) for m in c['team'])
    values = ''.join('<div><h3>%s</h3><p>%s</p></div>' % (e(v['t']), e(v['b'])) for v in c['values'])
    promises = ''.join('<li>%s</li>' % e(x) for x in c['promises'])
    story = ''.join('<li><span class="when">%s</span><h3>%s</h3><p>%s</p></li>' % (e(s['when']), e(s['title']), e(s['body']))
                    for s in c['story'])
    stats = ''.join('<div><b>%s</b><span>%s</span></div>' % (e(s['n']), e(s['t'])) for s in c['stats'])
    links = ''.join('<a href="%s">%s</a>' % (e(h), e(t)) for t, h in c['links'])
    return '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<link rel="alternate" hreflang="nb" href="%(nb)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="x-default" href="%(nb)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Phoniq">
<meta property="og:url" content="%(url)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="%(site)s/assets/img/cond-vessel.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#04150f">
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/phoniq.css">
<style>%(style)s</style>
<script type="application/ld+json">%(org)s</script>
<script type="application/ld+json">%(about)s</script>
</head>
<body>
<header style="background: var(--canvas);"><div class="wrap top">
  <a href="%(home)s" style="display: flex;"><img src="/assets/phoniq-logo.svg" alt="Phoniq" style="height: 36px; width: auto; display: block;"></a>
  <nav><a href="%(home)s">%(homeLabel)s</a><a class="lang" href="%(otherHref)s" hreflang="%(otherLang)s" lang="%(otherLang)s">%(otherLabel)s</a></nav>
</div></header>
<main>
  <section class="hero"><div class="wrap">
    <span class="label">%(label)s</span>
    <h1>%(h1)s</h1>
    <p class="lead">%(lead)s</p>
  </div></section>
  <section id="team"><div class="wrap">
    <span class="label">%(teamLabel)s</span>
    <h2 style="max-width: 22ch;">%(teamTitle)s</h2>
    <img class="team-img" src="/assets/img/founders.jpg" width="1600" height="457" alt="%(teamImgAlt)s" loading="lazy">
    <div class="people">%(team)s</div>
    <p class="note">%(teamNote)s</p>
  </div></section>
  <section><div class="wrap">
    <div class="split">
      <h2>%(storyTitle)s</h2>
      <ol class="story">%(story)s</ol>
    </div>
    <div class="stats">%(stats)s</div>
  </div></section>
  <section><div class="wrap split">
    <h2>%(aheadTitle)s</h2>
    <p class="ahead">%(ahead)s</p>
  </div></section>
  <section id="verdier"><div class="wrap">
    <span class="label">%(valuesLabel)s</span>
    <h2 style="max-width: 22ch;">%(valuesTitle)s</h2>
    <div class="values">%(values)s</div>
    <ul class="promises">%(promises)s</ul>
  </div></section>
  <section id="kontakt"><div class="wrap split">
    <div><h2>%(contactTitle)s</h2><p class="body" style="margin-top: 16px;">%(contactLead)s</p></div>
    <div>
      <dl>
        <dt>%(salesLabel)s</dt><dd><a href="mailto:skage@phoniq.no">skage@phoniq.no</a></dd>
        <dt>%(postLabel)s</dt><dd><a href="mailto:post@phoniq.no">post@phoniq.no</a></dd>
        <dt>Phoniq AS</dt><dd>Hunstadsvingen 11C, 5053 Bergen</dd>
        <dt>%(orgNr)s</dt><dd>937 389 086</dd>
      </dl>
      <div class="more">%(links)s</div>
    </div>
  </div></section>
</main>
<footer><div class="wrap"><span>Phoniq AS · Bergen</span><span>%(orgNr)s 937 389 086</span></div></footer>
</body>
</html>
''' % dict(c, lang=lang, url=url, nb=nb, en=en, site=SITE, style=STYLE,
           title=e(c['title']), desc=e(c['desc']), label=e(c['label']), h1=e(c['h1']), lead=e(c['lead']),
           storyTitle=e(c['storyTitle']), aheadTitle=e(c['aheadTitle']), ahead=e(c['ahead']),
           contactTitle=e(c['contactTitle']), contactLead=e(c['contactLead']),
           salesLabel=e(c['salesLabel']), postLabel=e(c['postLabel']), homeLabel=e(c['homeLabel']),
           otherLang=c['other'][0], otherHref=c['other'][1], otherLabel=c['other'][2],
           story=story, stats=stats, links=links, team=team, values=values, promises=promises,
           teamLabel=e(c['teamLabel']), teamTitle=e(c['teamTitle']), teamImgAlt=e(c['teamImgAlt']),
           teamNote=e(c['teamNote']), valuesLabel=e(c['valuesLabel']), valuesTitle=e(c['valuesTitle']),
           org=json.dumps(organization(c['desc']), ensure_ascii=False),
           about=json.dumps(about, ensure_ascii=False))


def main():
    for lang in COPY:
        out = os.path.join(ROOT, COPY[lang]['out'])
        open(out, 'w', encoding='utf-8').write(page(lang))
        print('%-14s %6d bytes' % (COPY[lang]['out'], os.path.getsize(out)))


if __name__ == '__main__':
    main()
    import add_head
    add_head.main([os.path.join(ROOT, COPY[lang]['out']) for lang in COPY])

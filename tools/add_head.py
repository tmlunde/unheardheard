#!/usr/bin/env python3
"""Put the shared head blocks right after <head> in every page of phoniq.no:
the red-dot favicon (ICONS) and the consent-gated Google Analytics block
(tools/gtm-block.html). Idempotent: replaces existing blocks and drops any
other icon tags.

    python3 -I tools/add_head.py            # all pages
    python3 -I tools/add_head.py FILE...    # given files

build_home.py and whitepapers.py call this themselves.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = ('<!-- icons:start --><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
         '<link rel="icon" href="/assets/favicon.ico" sizes="48x48">'
         '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><!-- icons:end -->')
BLOCK = open(os.path.join(ROOT, 'tools', 'gtm-block.html'), encoding='utf-8').read().strip()
PAGES = ['index.html', 'en/index.html', 'om.html', 'en/about.html', 'baerekraft.html', 'en/sustainability.html', 'ylda.html', 'personvern.html', 'Whitepapers/*.html']


def apply(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\n?<!-- gtm:start -->.*?<!-- gtm:end -->', '', s, flags=re.S)
    s = re.sub(r'\n?<!-- icons:start -->.*?<!-- icons:end -->', '', s, flags=re.S)
    s = re.sub(r'\n?[ \t]*<link rel="(?:shortcut )?icon"[^>]*>|\n?[ \t]*<link rel="apple-touch-icon"[^>]*>', '', s)
    s, n = re.subn(r'(<head[^>]*>)', lambda m: m.group(1) + '\n' + BLOCK + '\n' + ICONS, s, count=1, flags=re.I)
    assert n == 1, 'no <head> in ' + path
    open(path, 'w', encoding='utf-8').write(s)


def main(files=None):
    files = files or sorted(f for g in PAGES for f in glob.glob(os.path.join(ROOT, g)))
    for f in files:
        apply(f)
    return files


if __name__ == '__main__':
    for f in main(sys.argv[1:]):
        print('head ->', os.path.relpath(f, ROOT))

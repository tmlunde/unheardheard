#!/usr/bin/env python3
"""Put the consent-gated Google Analytics block (tools/gtm-block.html) right after <head>
in every page of phoniq.no. Idempotent: replaces an existing block.

    python3 -I tools/add_tracking.py            # all pages
    python3 -I tools/add_tracking.py FILE...    # given files

build_home.py and whitepapers.py call this themselves.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = open(os.path.join(ROOT, 'tools', 'gtm-block.html'), encoding='utf-8').read().strip()
PAGES = ['index.html', 'en/index.html', 'ylda.html', 'personvern.html', 'Whitepapers/*.html']


def apply(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\n?<!-- gtm:start -->.*?<!-- gtm:end -->', '', s, flags=re.S)
    s, n = re.subn(r'(<head[^>]*>)', lambda m: m.group(1) + '\n' + BLOCK, s, count=1, flags=re.I)
    assert n == 1, 'no <head> in ' + path
    open(path, 'w', encoding='utf-8').write(s)


def main(files=None):
    files = files or sorted(f for g in PAGES for f in glob.glob(os.path.join(ROOT, g)))
    for f in files:
        apply(f)
    return files


if __name__ == '__main__':
    for f in main(sys.argv[1:]):
        print('tracking ->', os.path.relpath(f, ROOT))

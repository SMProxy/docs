#!/usr/bin/env python3
"""Validate the published SEO contract for every sitemap page (stdlib only)."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

site = Path(sys.argv[1] if len(sys.argv) > 1 else 'public')
base = 'https://docs.smproxy.io/'

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []; self.meta = {}; self.lang = ''; self.title = ''; self.schema = []
        self.capture = None; self.payload = ''
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang', '')
        if tag == 'link': self.links.append(a)
        if tag == 'meta': self.meta[a.get('name', a.get('property'))] = a.get('content', '')
        if tag == 'title': self.capture = 'title'
        if tag == 'script' and a.get('type') == 'application/ld+json': self.capture = 'json'; self.payload = ''
    def handle_data(self, data):
        if self.capture == 'title': self.title += data
        if self.capture == 'json': self.payload += data
    def handle_endtag(self, tag):
        if tag == 'title': self.capture = None
        if tag == 'script' and self.capture == 'json': self.schema.append(json.loads(self.payload)); self.capture = None

ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
urls = [n.text for n in ET.parse(site/'sitemap.xml').findall('s:url/s:loc', ns)]
assert urls and len(urls) == len(set(urls))
pages = {}
for url in urls:
    assert url.startswith(base), url
    path = urlsplit(url).path.lstrip('/')
    file = site/path/'index.html' if not path or path.endswith('/') else site/path
    pages[url] = Page(file.read_text())
for url, page in pages.items():
    assert [a.get('href') for a in page.links if a.get('rel') == 'canonical'] == [url], url
    assert page.lang == ('en' if urlsplit(url).path.startswith('/en/') else 'ru'), url
    assert page.meta.get('description') and len(page.meta['description']) > 50, url
    assert 'noindex' not in page.meta.get('robots', '').lower(), url
    alt = {a['hreflang']: a['href'] for a in page.links if 'hreflang' in a}
    assert set(alt) == {'ru', 'en', 'x-default'}, (url, alt)
    assert alt[page.lang] == url and alt['x-default'] == alt['ru'], url
    for lang in ['ru', 'en']:
        assert alt[lang] in pages, (url, alt)
        other = {a['hreflang']: a['href'] for a in pages[alt[lang]].links if 'hreflang' in a}
        assert other == alt, (url, 'non-reciprocal hreflang')
    assert page.meta['og:url'] == url and page.meta['og:title'] == page.title, url
    assert page.meta['og:description'] == page.meta['description'], url
    assert page.meta['twitter:description'] == page.meta['description'], url
    assert len(page.schema) == 1, url
    schema = page.schema[0]
    if schema['@type'] == 'BreadcrumbList':
        items = schema['itemListElement']
        assert [i['position'] for i in items] == list(range(1, len(items)+1)), url
        assert items[-1]['item'] == url and all(i['item'] in pages for i in items), url
    else: assert schema['@type'] == 'WebSite' and schema['url'] == url, url
for attr in ['title', 'description']:
    counts = Counter(getattr(p, attr) if attr == 'title' else p.meta[attr] for p in pages.values())
    assert all(n == 1 for n in counts.values()), (attr, 'duplicate metadata')
assert 'Sitemap: '+base+'sitemap.xml' in (site/'robots.txt').read_text()
assert not (site/'geo').exists() or (site/'geo/geoip.dat').stat().st_size > 100000
print(f'SEO OK: {len(pages)} pages, unique titles/descriptions, canonical, reciprocal absolute hreflang, social metadata, JSON-LD and robots.txt')

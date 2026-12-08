"""Complete the HTML metadata emitted by Material/static-i18n; no JS required."""
import html
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = None
        self.alternates = {}
        self.lang = None
        self.description = None
        self.title = ''
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        elif tag == 'title':
            self.in_title = True
        elif tag == 'meta' and a.get('name') == 'description':
            self.description = a.get('content')
        elif tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')
        elif tag == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'):
            self.alternates[a['hreflang']] = a['href']

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def on_post_page(output, page, config):
    head = Head()
    head.feed(output)
    if not head.canonical:
        return output
    canonical = head.canonical
    alternates = {lang: urljoin(canonical, url) for lang, url in head.alternates.items()}
    # Google's HTML hreflang guidance requires fully qualified URLs.
    def absolute_alternate(match):
        tag = match.group(0)
        if 'hreflang=' not in tag:
            return tag
        return re.sub(r'href="([^"]+)"', lambda m: 'href="' + html.escape(urljoin(canonical, html.unescape(m[1])), quote=True) + '"', tag)
    output = re.sub(r'<link\b[^>]*>', absolute_alternate, output)
    tags = []
    if 'ru' in alternates and 'x-default' not in alternates:
        tags.append('<link rel="alternate" hreflang="x-default" href="' + html.escape(alternates['ru'], quote=True) + '">')
    en = head.lang == 'en'
    metadata = {
        'og:type': 'website',
        'og:title': head.title,
        'og:description': head.description,
        'og:url': canonical,
        'og:site_name': 'SMProxy documentation' if en else 'Документация SMProxy',
        'og:locale': 'en_US' if en else 'ru_RU',
    }
    for key, value in metadata.items():
        tags.append(f'<meta property="{key}" content="{html.escape(value or "", quote=True)}">')
    tags.append('<meta property="og:locale:alternate" content="' + ('ru_RU' if en else 'en_US') + '">')
    for key, value in {'twitter:card': 'summary', 'twitter:title': head.title, 'twitter:description': head.description}.items():
        tags.append(f'<meta name="{key}" content="{html.escape(value or "", quote=True)}">')
    origin = 'https://docs.smproxy.io/'
    prefix = 'en/' if en else ''
    path = urlsplit(canonical).path.removeprefix('/' + prefix).strip('/')
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home' if en else 'Главная', 'item': origin + prefix}]
    if path:
        section = path.split('/')[0]
        if section in ('dev-docs', 'settings') and '/' in path:
            name = ('Provider integration' if en else 'Интеграция провайдеров') if section == 'dev-docs' else ('App settings' if en else 'Настройки приложения')
            items.append({'@type': 'ListItem', 'position': 2, 'name': name, 'item': origin + prefix + section + '/'})
        items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': page.title, 'item': canonical})
        schema = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}
    else:
        schema = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': metadata['og:site_name'], 'url': canonical, 'inLanguage': head.lang}
    payload = json.dumps(schema, ensure_ascii=False).replace('<', '\\u003c')
    tags.append('<script type="application/ld+json">' + payload + '</script>')
    return output.replace('</head>', '\n'.join(tags) + '\n</head>', 1)

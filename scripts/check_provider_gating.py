#!/usr/bin/env python3
"""Keep the two RU/EN Provider ID references identical to their shared snippets."""
from pathlib import Path
import sys
root = Path(__file__).resolve().parent.parent
errors = []
for language, suffix in [('ru', ''), ('en', '.en')]:
    expected = (root / f'snippets/provider-gating.{language}.md').read_text()
    for stem in ['provider-id', 'what-needs-an-active-provider-id']:
        path = root / f'docs/dev-docs/{stem}{suffix}.md'
        text = path.read_text()
        start, end = '<!-- provider-gating:start -->\n', '<!-- provider-gating:end -->'
        if start not in text or end not in text or text.split(start, 1)[1].split(end, 1)[0] != expected:
            errors.append(f'{path.relative_to(root)}: provider gating differs from shared reference')
        if '#gating' in text:
            errors.append(f'{path.relative_to(root)}: obsolete gating anchor')
    for key in ['s-fonts', 's-layout', 'banner-text', 'banner-bg-color', 'per-app-proxy-list-invert', 's-reconnect-on-update', 's-reality-disable-pq']:
        if f'`{key}`' not in expected:
            errors.append(f'{language}: missing {key}')
canonical = (root / 'DEVDOCS.md').read_text()
expected = (root / 'snippets/provider-gating.en.md').read_text().replace('## ', '### ')
if canonical.count(expected) != 2:
    errors.append('DEVDOCS.md: duplicated provider gating tables differ from shared reference')
if errors:
    print('\n'.join(errors));sys.exit(1)
print('Provider ID references: RU/EN pages and canonical tables synchronized')

#!/usr/bin/env python3
"""Build the s-Structure Lab from its sources.

    python3 tools/s-structure-lab/src/build.py

writes tools/s-structure-lab/index.html, a standalone page. With --body it also writes src/body.html, the same
page without the document skeleton, as published to claude.ai. Standard library only.
"""
import json
import os
import sys

d = os.path.dirname(os.path.abspath(__file__))
read = lambda n: open(os.path.join(d, n), encoding='utf-8').read()
parts = {'CORE': read('core.js'), 'HANDLER': read('handler.js'), 'UI': read('ui.js')}
for name, txt in parts.items():
    assert '</script' not in txt.lower(), name
body = read('page.html')
for name, txt in parts.items():
    body = body.replace('/*@' + name + '@*/', txt)
body = body.replace('/*@BASES@*/', json.dumps(json.load(open(os.path.join(d, 'bases.json'))), separators=(',', ':')))
if '--body' in sys.argv:
    open(os.path.join(d, 'body.html'), 'w', encoding='utf-8').write(body)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"></head><body>\n' + body + '\n</body></html>\n')
open(os.path.join(d, '..', 'index.html'), 'w', encoding='utf-8').write(page)
print('index.html:', len(page), 'bytes')

#!/usr/bin/env python3
"""Builds the slides into one HTML file (images embedded, opens without a network).
   python3 build.py [out.html]   (default: $AIZA_OUTBOX/<title-slug>.html)
Sources: deck.css (sizes in px at 1920x1080), slides/NN-*.html (one <section> each, in name order;
<aside> = speaker notes, <div class="pno"></div> = page number), images/, viewer.css, viewer.js."""
import base64, glob, mimetypes, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
TITLE = '情報通信実験第5 ガイダンス'
FONTS = 'https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&family=Noto+Sans+JP:wght@400;700&family=JetBrains+Mono:wght@400;700&display=swap'
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('AIZA_OUTBOX', H), 'ictex5-guidance.html')

def rd(p): return open(os.path.join(H, p), encoding='utf-8').read()
def scale(css):  # 1 design px -> var(--u), so the slide scales with CSS alone
    return re.sub(r'(?<![\w.#-])(\d+(?:\.\d+)?)px', lambda m: '0' if float(m.group(1)) == 0 else f'calc({m.group(1)}*var(--u))', css)
def embed(m):
    p = os.path.join(H, m.group(2)); t = mimetypes.guess_type(p)[0]
    return f'{m.group(1)}="data:{t};base64,{base64.b64encode(open(p, "rb").read()).decode()}"'

files = sorted(glob.glob(os.path.join(H, 'slides', '*.html')))
n = len(files); sections = []
for i, f in enumerate(files, 1):
    s = open(f, encoding='utf-8').read().strip()
    s = s.replace('<div class="pno"></div>', f'<div class="pno">{i} / {n}</div>')
    s = re.sub(r'(src)="(images/[^"]+)"', embed, s)
    s = re.sub(r'style="([^"]*)"', lambda m: 'style="' + scale(m.group(1)) + '"', s)
    sections.append(s)
html = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<link rel="stylesheet" href="{FONTS}">
<style>
{scale(rd('deck.css'))}
{rd('viewer.css')}
</style></head><body>
<div id="stage">
{chr(10).join(sections)}
</div>
<div id="notes"></div>
<div id="hint">← → でめくる / N でノート / F で全画面</div>
<script>
{rd('viewer.js')}
</script></body></html>
'''
open(OUT, 'w', encoding='utf-8').write(html)
print(f'{OUT}: {n} slides, {len(html) // 1024} KB')

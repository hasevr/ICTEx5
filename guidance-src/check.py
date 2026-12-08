#!/usr/bin/env python3
"""Checks the built slides in headless Chromium: lists anything sticking out of a slide, and with --shots
saves a screenshot of every slide (shots/NN.png, 1920x1080) to look at.
   python3 check.py [built.html] [--shots]"""
import os, subprocess, sys, html, re, tempfile
H = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
f = os.path.abspath(args[0] if args else os.path.join(os.environ.get('AIZA_OUTBOX', H), 'ictex5-guidance.html'))
C = ['chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars']
dom = subprocess.run(C + ['--window-size=1920,1080', '--virtual-time-budget=8000', '--dump-dom', f'file://{f}?check'],
                     capture_output=True, text=True, timeout=120).stdout
m = re.search(r'<pre id="checkresult">(.*?)</pre>', dom, re.S)
res = html.unescape(m.group(1)) if m else 'check did not finish'
print(res)
if '--shots' in sys.argv:
    out = os.path.join(H, 'shots'); os.makedirs(out, exist_ok=True)
    n = len(re.findall(r'<section', open(f, encoding='utf-8').read()))
    for i in range(1, n + 1):
        subprocess.run(C + ['--window-size=1920,1080', '--virtual-time-budget=3000', f'--screenshot={out}/{i:02d}.png', f'file://{f}#{i}'], capture_output=True, timeout=60)
    print(f'{n} screenshots in {out}')
sys.exit(0 if res == 'OK' else 1)

# check.py --shots の画像(shots/NN.png)を各スライドの全面に貼り、発表者ノート(<aside>)をノートに入れた PowerPoint を作る
#   ~/venvs/pptx/bin/python tools/build_pptx.py [out.pptx]   (既定: $AIZA_OUTBOX/ictex5-guidance.pptx)
import glob, html, os, re, sys
from pptx import Presentation
from pptx.util import Emu
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('AIZA_OUTBOX', H), 'ictex5-guidance.pptx')
files = sorted(glob.glob(os.path.join(H, 'slides', '*.html')))
prs = Presentation(); prs.slide_width = Emu(12192000); prs.slide_height = Emu(6858000)
for k, f in enumerate(files, 1):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(os.path.join(H, 'shots', f'{k:02d}.png'), 0, 0, prs.slide_width, prs.slide_height)
    m = re.search(r'<aside>(.*?)</aside>', open(f, encoding='utf-8').read(), re.S)
    if m: s.notes_slide.notes_text_frame.text = html.unescape(re.sub('<[^>]+>', '', m.group(1))).strip()
prs.core_properties.title = '情報通信実験第5 ガイダンス'
prs.save(OUT); print(f'{OUT}: {len(files)} slides')

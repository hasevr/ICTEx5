# 確認用: slides-png の指定範囲を並べた一覧画像を作る  python sheet.py 開始 終了 出力
import sys, os
from PIL import Image
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shots')
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ims = [Image.open(f'{d}/{i:02d}.png').resize((640, 360)) for i in range(a, b + 1)]
rows = (len(ims) + 1) // 2
s = Image.new('RGB', (1280, 360 * rows), 'white')
for k, im in enumerate(ims):
    s.paste(im, ((k % 2) * 640, (k // 2) * 360))
s.save(out)

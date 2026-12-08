# 情報通信実験第5 ガイダンスのスライド

第1回(12/9)の最初に話す全体像。できあがりは `../slides/guidance.html`(授業のサイトのトップからリンク)と `../slides/guidance.pdf`。1 枚ずつのファイルから、1 枚の HTML と PowerPoint を作る(作り方は ~/work/netsim-lt と同じ)。

- `slides/NN-*.html` — 1 枚 1 ファイル(`<section>` 1 つ)。並びはファイル名の順。`<aside>` は発表者ノート
- `deck.css` — 見た目。1920×1080 の px で書く(作るときに画面に合わせて縮む単位に置き換わる)
- `viewer.css` / `viewer.js` — めくる(← →)・ノート(N)・全画面(F)。CSS だけで画面に合わせて縮む(スクリプトが止まる AI座 でも崩れない)
- `python3 build.py` — `$AIZA_OUTBOX/ictex5-guidance.html` を作る
- `python3 check.py --shots` — はみ出しを調べ(無ければ `OK`)、全スライドを `shots/` に 1920×1080 で撮る
- `~/venvs/pptx/bin/python tools/build_pptx.py` — `shots/` から `$AIZA_OUTBOX/ictex5-guidance.pptx`(画像+ノート)を作る

直すときは、そのスライドのファイルだけを直し、`build.py` → `check.py --shots` → `tools/build_pptx.py` の順に走らせる。
Drive の Doc/class/EX5 の「情報通信実験第5_ガイダンス.html / .pptx」も差し替える。

サイトに載せるときは `python3 build.py ../slides/guidance.html` で作り、PDF は `check.py --shots` の画像から作って `../slides/guidance.pdf` に置く。

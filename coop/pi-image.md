---
title: (教員・TA 向け)Raspberry Pi のイメージと授業前の確認
parent: 組み込みマイコンボードの協調動作実験
nav_order: 9
---

# (教員・TA 向け)Raspberry Pi のイメージと授業前の確認
{: .no_toc }

学生は、配布するイメージ `ictex5-coop.img.xz` を**実験の最初に大学の Box からダウンロード**し(遅いときは USB メモリから)、balenaEtcher などで SD カードにそのまま書き込みます
([準備と動作確認](setup.html) の 2.)。書き込みツールでの設定は不要です。
前年度までの 2019 年の Raspbian Buster のイメージと、その更新作業は使いません。

1. TOC
{:toc}

## イメージの中身

公式の **Raspberry Pi OS Lite(64-bit、Trixie、2026-10-06 版)** の起動用の領域(FAT)にある cloud-init の設定ファイル `user-data` だけを
書き換えたものです(OS 本体には手を加えていません)。初回の起動で次が行われます。

- ユーザー `pi` を作る。パスワードは全員共通(**[教員用の Scrapbox](https://scrapbox.io/ICTEx5Teach/協調動作実験_Raspberry_Pi_イメージ(教員用)) に記載**。非公開のプロジェクト。この公開サイトには書かない)。sudo はパスワードなし。
- SSH を有効にし、パスワードでのログインを許可する。
- ホスト名を `ictex5-<有線LAN の MAC アドレスの末尾4桁>` にする(全員が同じイメージでも名前が重ならない)。
- ログイン画面(ディスプレイ)に IP アドレスとホスト名を表示する。IP アドレスが割り当てられた後に画面を表示し直す
  (`ictex5-show-ip.service`)。2回目以降の起動でも表示される。
- タイムゾーン `Asia/Tokyo`、キーボード `jp`。
- **Flask(`python3-flask`)と git** を入れる。起動用の領域の `ictex5-debs/` に Debian trixie の `.deb`(依存を含む7個、約 11 MB)を入れてあり、
  初回の起動で `dpkg -i` してから消す。**ネットワークも時計も不要**です。

サンプルのサーバ(`app.py`)は Python の標準ライブラリだけで動くので Flask は必須ではありませんが、自由制作や発展課題で使えるよう入れてあります。
`app.py` は PC から `scp` で送るので、Raspberry Pi からインターネットに届かなくても、時計が合っていなくても、実験には影響しません。

## 作り直すとき

1. 公式の Raspberry Pi OS Lite(64-bit)の `.img.xz` を取り、展開する。
2. 最初のパーティション(FAT)の `user-data` を、このリポジトリの [`hardware/raspberrypi/user-data`](https://github.com/hasevr/ICTEx5/blob/main/hardware/raspberrypi/user-data)
   で置き換える。パスワードの行(`passwd:`)は、`openssl passwd -6 '<パスワード>'` で作ったハッシュにする。
   Windows・Mac なら、イメージを一度 SD カードに書き込み、PC で見える `bootfs` の `user-data` を書き換えてから吸い出してもよい。
3. Flask と git の `.deb` を、最初のパーティションの `ictex5-debs/` に入れる(Debian trixie arm64 の `python3-flask`、`python3-werkzeug`、
   `python3-itsdangerous`、`python3-click`、`git`、`git-man`、`liberror-perl`。元の OS の版で足りない依存が変わることがあるので確かめる)。
4. `xz -T0` で圧縮して配る。

## 用意するもの

- **大学の Box**(`_hase/class`。学内のアカウントだけで見られる共有リンク)に `ictex5-coop.img.xz`(約 0.6 GB)を置いてある。
  共有リンク(学内のアカウントだけ): https://science-tokyo.box.com/s/n4d0z45l3kwk27la12ddxf57ofmopyyn 。準備と動作確認のページに載せてある。学生は当日、実験室でダウンロードする。共通パスワードのハッシュが入っているので、GitHub Pages のような公開の場所には置かない。
  元のファイルは、教員の Google Drive の Doc/class/EX5 にある。
- **USB メモリ**(同じファイル)を数本。全員が一度にダウンロードして遅くなったときに、Box と併用する。
- SD カードリーダー(PC に SD スロットが無い学生向け)。Type-A と Type-C の両方があるとよい。
- 実験室のディスプレイ(DVI 入力)と、キットの HDMI-DVI ケーブル。LAN ケーブル(各席の情報コンセントの有線ポート1 につなぐ)。

## 授業の前に確かめること

1. **1 台、学生と同じ手順で作ってみる**([準備と動作確認](setup.html) の 2.〜4.)。
   画面に IP アドレスとホスト名が出ること、その IP アドレスで `ssh pi@...` と共通のパスワードでログインできること、
   所要時間(書き込み・初回の起動)を確かめる。
2. **ネットワーク**
   実験室は VLSI 設計室(VDC)。ネットワークの担当者は当日その場にいないので、前もって TA などが実機で確かめておく。
   - 構成: 各席の情報コンセントの**有線ポート1**(一番上、オレンジ色のケーブル)と無線LAN の `VDC-EX5-2G`(2.4 GHz)・`VDC-EX5-5G`(5 GHz)は
     同じサブネット(10.0.21.x)。Raspberry Pi は有線ポート1 につなぐ。有線ポート2(緑)は別のサブネット(10.0.22.x、サブネット間の通信も可の設定)。
     無線LAN のパスワードは室内のホワイトボード。
   - 有線ポート1 の Raspberry Pi が DHCP で IP アドレスを取れる(画面に出る)こと。
   - `VDC-EX5-2G` の ESP32 から Raspberry Pi の 50000 番ポートに HTTP が届くこと(`esp log` に `status=200`)。
   - `VDC-EX5-5G` の PC から、Raspberry Pi のページ(`http://<IP>:50000/`)がブラウザで開け、`ssh pi@<IP>` でログインできること。
   - 無線LAN がゲストネットワークでなく、AP の隔離(端末どうしの通信の遮断)が無効であること(上の3つが通れば足りる)。

## よくあるつまずき

- Raspberry Pi Imager で書き込み、「OS のカスタマイズ」を適用した → イメージの設定が上書きされる。「いいえ」と答えるか、balenaEtcher を使わせる。
- 電源を入れてからディスプレイをつないだ → 画面が出ない。電源を入れ直す。
- PC の USB から Raspberry Pi に給電している → 電流不足で不安定になる。キットの 5 V 3 A の USB 電源を使わせる。
- PC のストレージを書き込み先に選びかける → 書き込みツールの画面で、容量と名前を必ず確かめさせる。

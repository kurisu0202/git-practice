#!/usr/bin/env python3
"""games/ の各ゲーム（claude.ai の Artifact 用の書き方）から、GitHub Pages 用のページを docs/ に作る。

使い方: python3 tools/build_pages.py
"""
import pathlib, re, shutil
root = pathlib.Path(__file__).resolve().parent.parent
# (元のファイル, 出力先フォルダ, 説明文)
GAMES = [
    ("lantern-labyrinth.html", "", "ふたりで潜る、灯りのダンジョン。スマホで遊べる協力ローグライクアクション。"),
    ("aether-front.html", "aether-front", "装備を組み、地形を読み、チームで勝つ。最大6人の市街戦。"),
    ("seventh-night.html", "seventh-night", "昼に集め、建て、備える。大群の夜を仲間と生き延びるサバイバル。"),
    ("ponpon.html", "ponpon", "さわると音が鳴る、ちいさな子ども向けのタッチ遊び。"),
]
NO_NET = {"ponpon.html"}  # 通信を使わないゲーム（PeerJS を読み込まない）
HEAD = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0910">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>{title}</title>
<style>
:root{{color-scheme:dark;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}}
body{{margin:0;font-size:14px}}
img{{max-width:100%}}
</style>
{net}</head>
<body>
"""
NET = """<!-- 2人以上のブラウザを直接つなぐための PeerJS（WebRTC） -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/peerjs/1.5.4/peerjs.min.js"></script>
"""
for name, sub, desc in GAMES:
    src = (root / "games" / name).read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", src).group(1)
    src = re.sub(r"<title>.*?</title>\n", "", src, count=1)
    src = re.sub(r'<link rel="artifact-thumbnail"[^>]*>\n', "", src, count=1)
    out = root / "docs" / sub
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(HEAD.format(desc=desc, title=title, net="" if name in NO_NET else NET) + src + "\n</body>\n</html>\n", encoding="utf-8")
    print("wrote", out / "index.html")
shutil.copyfile(root / "games" / "thumb.png", root / "docs" / "thumb.png")
# ぽんぽんたっちの音（フリー音源。出どころは games/ponpon-snd/CREDITS.md）
shutil.copytree(root / "games" / "ponpon-snd", root / "docs" / "ponpon" / "snd", dirs_exist_ok=True)

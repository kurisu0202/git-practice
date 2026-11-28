#!/usr/bin/env python3
"""games/lantern-labyrinth.html（claude.ai の Artifact 用）から、GitHub Pages 用の docs/index.html を作る。

使い方: python3 tools/build_pages.py
"""
import pathlib, re, shutil
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "games" / "lantern-labyrinth.html").read_text(encoding="utf-8")
src = src.replace('<title>ランタン迷宮</title>\n', '', 1)
src = re.sub(r'<link rel="artifact-thumbnail"[^>]*>\n', '', src, count=1)
head = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
<meta name="description" content="ふたりで潜る、灯りのダンジョン。スマホで遊べる協力ローグライクアクション。">
<meta name="theme-color" content="#0b0910">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>ランタン迷宮</title>
<style>
:root{color-scheme:dark;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}
body{margin:0;font-size:14px}
img{max-width:100%}
</style>
<!-- 2人のブラウザを直接つなぐための PeerJS（WebRTC） -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/peerjs/1.5.4/peerjs.min.js"></script>
</head>
<body>
"""
out = root / "docs"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(head + src + "\n</body>\n</html>\n", encoding="utf-8")
shutil.copyfile(root / "games" / "thumb.png", out / "thumb.png")
print("wrote", out / "index.html")

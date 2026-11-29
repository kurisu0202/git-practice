# ランタン迷宮（公開用ページ）

`docs/index.html` は `games/lantern-labyrinth.html` から自動で作られます。直接は編集せず、元のファイルを直してから次を実行してください。

```
python3 tools/build_pages.py
```

2人プレイは PeerJS（WebRTC）でブラウザどうしを直接つなぎます。進行状況は各自のブラウザ内に保存されます。

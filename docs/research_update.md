# 研究紹介・研究業績

研究プロジェクトは数年継続する研究課題を単位に、`hugo new projects/my-project.ja.md` で作成。英語は同じbasenameの `.en.md`。`project_id` は公開後固定し、日英で同じ値にする。`areas` は `research_areas.yaml` のIDを複数指定可能。status は active / open-topic / completed。draft は公開準備状態であり秘密保護ではない。

公開可能な概要・背景・課題・アプローチ・成果・応用・今後の研究課題・画像等を記載する。第2弾でYouTube・GIF・MP4用shortcodeを用意する。未発表の機密情報は登録しない。

業績の正本はresearchmap。教員別の公開書誌情報を `data/publications/nakashima.yaml`, `kusunoki.yaml` に格納する。手動補足は `manual.yaml`。同じ共著論文が両教員に含まれても重複除去しない。安定したIDを使用し再取得時にも維持する。生JSON/CSVは公開リポジトリ外へ保存。取得・変換の実装は実データの項目と公開範囲を確認してから行う。

`annotations.yaml` の `representative` に `nakashima:record-id` 等の参照を並べ、`projects` にプロジェクトIDごとの関連業績参照を並べる。これにより業績本文を複製しない。必要に応じて手動補足のリンクを別途管理する（第2弾で表示）。

## 図・動画の追加

Markdown本文で以下を使用できます（パス・YouTube IDは実データに置き換えます）。

```markdown
{{< figure src="images/research/example.png" alt="図の説明" caption="図のキャプション" >}}
{{< youtube id="VIDEO_ID_11" title="動画の説明" >}}
{{< video src="videos/demo.mp4" caption="動画の説明" >}}
```

図（GIFを含む）・動画・共同研究先データの公開許諾を確認します。`research_areas.yaml` の `image` を指定するとトップの模式図を差し替えられます。

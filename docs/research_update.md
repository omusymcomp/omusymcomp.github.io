# 研究紹介・研究業績

研究プロジェクトは数年継続する研究課題を単位に、`hugo new projects/my-project.ja.md` で作成。英語は同じbasenameの `.en.md`。`project_id` は公開後固定し、日英で同じ値にする。`areas` は `research_areas.yaml` のIDを複数指定可能。status は active（現在の研究）/ completed（過去の研究）の2種類。継続状況は教員が確認する。draft は公開準備状態であり秘密保護ではない。

公開可能な研究概要・研究背景と目的・研究手法・研究成果・図や動画を記載する。関連業績は annotations.yaml から自動表示する。応用可能性は必要に応じて背景または成果に含める。今後の研究課題や配属後の募集テーマは明示しない。配属・進学希望者には現在の研究内容と成果を参考にしてもらう。未発表の機密情報は登録しない。

業績の正本はresearchmap。教員別の公開書誌情報を `data/publications/nakashima.yaml`, `kusunoki.yaml` に格納する。手動補足は `manual.yaml`。同じ共著論文が両教員に含まれても重複除去しない。安定したIDを使用し再取得時にも維持する。生JSON/CSVは公開リポジトリ外へ保存。取得・変換の実装は実データの項目と公開範囲を確認してから行う。

## researchmapからのデータ取得（2026年11月方針）

API利用にはJSTへの申請・承認が必要なため、当面は研究者本人によるJSONエクスポートを利用する。

1. researchmapにログインし、マイポータルの歯車から設定を開く。
2. 「研究者・業績エクスポート」を選択し、「エクスポート」を押す。
3. 出力形式はJSON、出力対象は論文・MISC・書籍等出版物・講演・口頭発表等のみ。期間は指定しない。業績ごとに別ファイルとする。
4. 完了後にダウンロードし、表示されたZIPパスワードでローカルに解凍する。
5. 公開対象でない業績・非公開項目・個人情報を除外したデータだけを変換に渡す。公開可否が不明なら公開しない。元のZIPやJSONは公開リポジトリへ入れない。
6. 変換後のYAMLの件数、業績ID、原題、著者、出版年、媒体、言語、種別、DOI等を確認し、PRで更新する。代表業績・関連業績の参照IDを維持する。

公式マニュアル: https://guide.researchmap.jp/index.php?title=Researchmap利用者マニュアル/研究者用/登録、更新/研究者・業績エクスポート
API申請案内: https://researchmap.jp/public/other-document/application

実データでJSONL形式（各行に insert と merge）を確認し、`scripts/import_researchmap.py` を実装した。全業績を含む一つのJSONLでも処理できる。公開プロフィールURLへの直接アクセスは未確認。

```bash
python scripts/import_researchmap.py private-import/rm_achievements.jsonl data/publications/nakashima.yaml
python scripts/validate_data.py
```

楠木先生の場合は出力先を `data/publications/kusunoki.yaml` に変更する。公開データ（display=disclosed）の論文・MISC・書籍・講演のみを抽出する。元の業績種別と業績IDから安定ID（rm-種別-ID）を生成し、ユーザーIDは出力しない。出力はJSON記法のYAMLである。論文の種別が未設定ならその他、MISC・講演は会議名の語句で暫定分類する。言語情報がなければタイトルから暫定判定する。公開前に分類や言語を確認する。出版年やタイトルが未入力の場合は警告し、通常は出力を停止する。除外を確認してから --allow-incomplete を指定できる。

2026-11-30の初回取込: 中島先生の621レコードから513業績。対象外107件、出版年未入力1件（published_papers:23869071）を除外。既存のannotations.yamlは変更しない。代表業績は別途選定する。

`annotations.yaml` の `representative` に `nakashima:record-id` 等の参照を並べ、`projects` にプロジェクトIDごとの関連業績参照を並べる。これにより業績本文を複製しない。必要に応じて手動補足のリンクを別途管理する（第2弾で表示）。

## 図・動画の追加

Markdown本文で以下を使用できます（パス・YouTube IDは実データに置き換えます）。

```markdown
{{< figure src="images/research/example.png" alt="図の説明" caption="図のキャプション" >}}
{{< youtube id="VIDEO_ID_11" title="動画の説明" >}}
{{< video src="videos/demo.mp4" caption="動画の説明" >}}
```

図（GIFを含む）・動画・共同研究先データの公開許諾を確認します。`research_areas.yaml` の `image` を指定するとトップの模式図を差し替えられます。

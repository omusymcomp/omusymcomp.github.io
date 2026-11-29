# 共生コンピューティング研究室 Webサイト

大阪公立大学 / Laboratory of Symbiotic Computing

- 公開予定: https://omusymcomp.github.io/ （英語: `/en/`）
- 公開リポジトリ: `omusymcomp/omusymcomp.github.io` (Public)
- Hugo 0.170.1 / 外部テーマなし / GitHub Actions

## 現在の状態（第3弾：研究紹介素材）

設定・データ・原稿・HTML/CSS・CIを作成済み。配属説明会資料から抽出した研究図を4領域に配置し、日英の研究領域説明を拡充した。画像の公開権利は未確認のため、[素材確認表](docs/media_review.md) に基づき公開リポジトリへの登録前に確認する。Hugoの実ビルドと公開内容を確認するまでは公開しない。`PAGES_ENABLED` は未設定のままとする。
実データ未取得の項目は空配列または null。`examples/` は記入例であり、公開データではない。

## 学生・スタッフ向け：更新方法

1. GitHubで対象のファイルを開き、編集用ブランチを作成（Write権限がなければ管理者に依頼）。
2. MarkdownまたはYAMLを編集する。HTML/CSSは触らなくてよい。
3. Pull Requestをmain宛てに作成。変更理由・公開可否・確認事項を記載。
4. Actionsのデータ検証・ビルド結果を確認する。
5. 教員が内容を確認し、承認・マージ。公開設定を有効にした後はmainから自動公開。

### ニュース

GitHub Web上で `content/news/2026-11-29-sample.md` を作成するか、ローカルで以下を実行する。

```sh
hugo new news/2026-11-29-sample.md
```

言語接尾辞のない記事は日本語。英訳する場合は同じベース名で `2026-11-29-sample.en.md` を作る。公開前にタイトル・日付・内容・画像の権利を確認して `draft: false` にする。`draft: true` は非表示であって秘密ではない。公開できない原稿はこのリポジトリに置かない。
詳細は [ニュース更新](docs/news_update.md)。

### 年度更新

`data/students.yaml` の学年別人数と確認日、`data/careers.yaml` の就職先、`data/theses/YYYY.yaml` の年度別タイトルを更新する。学生・卒業生氏名、個別研究テーマ、就職年度・人数・学位論文著者名を記録しない。個人情報を含む元資料は別途非公開保管する。
詳細は [年度更新](docs/annual_update.md)。

### 研究紹介・業績

研究紹介は `content/projects/` のMarkdownで管理。業績は教員別データと `annotations.yaml` の参照IDで管理する。研究室のPublicationsは直近5暦年の選定業績、個人プロフィールは全期間、研究紹介は関連する全期間。トップに業績一覧は設けない。国内学会は日本語のみ。共著の重複除去はしない。
詳細は [研究紹介と業績](docs/research_update.md)。researchmapの生データは非公開領域に置き、公開項目のみ抽出する。変換プログラムは実際のエクスポート形式確認後に実装。

## 内部資料・公開前確認

ゼミ案内、計算機サーバー利用手順、未公開研究・学生の個人情報は別の Private リポジトリ `omusymcomp/lab-internal` で管理する。Public リポジトリではブランチ・PR・履歴・draftも公開され得る。秘密情報・元資料をコミットしない。画像・動画は公開許諾を確認する。

## 管理者向け

[管理手順](docs/administration.md) / [データ仕様](docs/data_contract.md) / [設計仕様](docs/design.md) / [構成図](docs/tree.txt)

ローカル検証（Python 3.12推奨、Hugoは公式リリースからインストール）:

```sh
python -m pip install -r scripts/requirements.txt
python scripts/validate_data.py
hugo config
```

第2弾のプレビューとビルド（英訳のないページの案内も生成）:

```sh
python scripts/build_site.py --serve
# Ctrl+C で終了後、公開用ビルド
python scripts/build_site.py
```

`public/` は生成物のためコミットしない。コンテンツとレイアウトは分離して管理する。

`--serve` は一時コピーでのプレビューです。編集内容を反映するには再起動してください。英語版未作成のページはビルド時に案内ページを生成し、日本語版へ誘導します。通常の `hugo server` では英語案内ページは生成されません。

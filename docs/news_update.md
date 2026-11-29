# ニュース追加

1記事=1 Markdown。日本語: `content/news/YYYY-MM-DD-slug.md`、英語: 同じベース名に `.en.md`。slugは英数字・ハイフンを使い、公開後は原則変更しない。ニュースの日付は実際の公開・活動日を記載。

```yaml
---
title: "ニュースのタイトル"
date: 2026-11-29T10:00:00+09:00
draft: true
categories: [conference]
tags: []
summary: "短い概要"
---
```

カテゴリ: `conference`, `award`, `publication`, `robocup`, `research`, `event`, `announcement`。
画像を `static/images/news/` に置き、Markdownで代替テキストと相対的なサイトルートからのURLを記載する（例 `![図の説明](/images/news/example.png)`）。公開前に権利を確認。非公開原稿をPublicへpushしない。

教員承認後 `draft: false`。第2弾の表示仕様: 最新5件をトップに表示、全件をニュース一覧に日付降順、年度・カテゴリで閲覧可能。英語未翻訳記事は日本語のみと明示し日本語記事へ誘導。

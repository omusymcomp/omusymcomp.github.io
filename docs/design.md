# 確定したデザイン・実装仕様（第2弾への引継ぎ）

統合レイアウト、A+B配色。本文白、トップの理念部分・フッター濃紺。細い金色の罫線、リンクは青緑。影を避け、余白とタイポグラフィで学術的な洗練を表現する。狭い画面はメニューを折りたたむ。画像の代替テキスト、キーボード操作、文字コントラストを検証する。大学ロゴは許諾確認まで使用しない。

| CSS変数 | 色 |
|---|---|
| primary | #142B45 |
| accent | #B9A16B |
| link | #287D80 |
| background | #FFFFFF |
| surface | #EDF3F5 |
| text | #263544 |
| border | #DFE5EB |

`static/css/` に colors.css / typography.css / layout.css / components.css / main.css を追加。色は一元管理。Markdown/YAMLに表示用HTMLを書かない。URLを変えずにデザインを差し替えられるようにする。

日本語は企業・配属前B3・他大学B4、英語は主に海外の博士課程進学希望者。日英のトップは理念、4研究領域、目的別案内、最新ニュース5件。業績一覧はトップに載せない。企業向けは日本語メニュー独立。個人プロフィールは教員のみ。

Hugoのファイル名ベースの翻訳を利用する。英訳なしのニュース・研究紹介は英語一覧に日本語のみと明示してリンクする。対応する英語URLへの直接アクセスでも案内が出るよう、`scripts/build_site.py` で公開日本語ページに対応する英語案内ページを一時ディレクトリに生成する。日本語原文へのリンクを示し、翻訳がある場合は生成しない。未公開ページの案内を生成しない。

第2弾のテンプレートは現行Hugoの `layouts/baseof.html`, `home.html`, `page.html`, `section.html`, `taxonomy.html`, `term.html`, `layouts/_partials`, `layouts/_shortcodes` を基本とする。情報が空の場合は掲載準備中とし架空データを掲載しない。

出典・確認事項: 2026年8月3日研究室紹介資料（スライド1–9）、大学の旧研究室ページ https://www.omu.ac.jp/i/scom/contact/ および https://www.omu.ac.jp/i/scom/members/ 。英語研究室名は壁打ち採用案、英語所属正式表記は未確認。最新学生数、就職先、学位論文、researchmap実データ、研究画像の公開許諾は未確認。

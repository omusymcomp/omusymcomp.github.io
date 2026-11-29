# データ仕様 v1

- `lab.yaml`: 研究室名、大学、所属、所在地、ミッション、理念、横断方針。日英の辞書。未確認の英語所属は空。
- `research_areas.yaml`: `areas` 配列、ID・日英名称・概要・画像パス。4つのIDは固定。
- `faculty.yaml`: `faculty` 配列、ID・日英氏名と職位・連絡先・researchmap・画像・プロフィール。学生データは含めない。
- `students.yaml`: `updated` (ISO日付文字列またはnull)、`counts` (学年別の非負整数またはnull)。
- `careers.yaml`: `organizations` 配列、`name` と任意の `name_en` のみ。
- `theses/YYYY.yaml`: `academic_year` (整数)、`master`/`bachelor` 配列、要素は `title` と任意の `title_en`, `language` (ja/en、原題英語の場合は en) のみ。
- `publications/{nakashima,kusunoki,manual}.yaml`: `items` 配列。必須 `id`, `title`, `authors`, `year`, `type`, `language`。任意 `venue`, `links`。`type`: journal / international-conference / domestic-conference / book / misc / presentation / other。`language`: ja / en / other。`links` は doi, pdf, arxiv, code, video, bibtex 等。IDはデータ源内で一意。参照は `source:id`。手動データを個人プロフィールに含める場合は `faculty_ids` を指定。
- `publications/annotations.yaml`: `representative` (参照IDの配列)、`projects` (project_idから参照ID配列への辞書)。任意の追加リンクは `links` (参照IDからリンク辞書)。
- `content/projects/`: YAML front matter: project_id, areas, status, draft, title, summary。日英で同じproject_idを用いる。status は active（現在の研究）または completed（過去の研究）のみ。継続状況を教員が確認してから公開する。今後の研究課題・募集テーマは掲載しない。

表示規則: Publicationsは代表フラグと直近5暦年の積集合。教員別の個人業績は全期間、個別研究は全期間。英語版では国内学会を非表示、英語の業績を共通表示。共著の書誌的な重複検査は行わない（ID参照の整合性検査のみ）。

未確認の値は空またはnull。記入例は `examples/` に置き公開しない。

researchmap取込由来の任意項目: `source_type`, `source_subtype`, `volume`, `number`, `starting_page`, `ending_page`。`source_type` と業績IDを用いた安定IDを維持する。未登録著者は空配列、未登録の出版年は要確認として取込から除外する。

教員の外部業績リンク: `google_scholar` と `scopus` は本人確認済みのプロフィールURL。未確認時は空文字とし、`google_scholar_search`（氏名検索）・`scopus_search`（著者検索）を明示的な検索リンクとして表示する。個別URL確認後は検索リンクより優先する。教員一覧と個別紹介で同一のpartialを利用する。

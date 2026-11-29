# 管理者向け手順

1. Organization `omusymcomp` で Public リポジトリ `omusymcomp.github.io` を用意し、既存リポジトリなら内容を確認してからブランチ上で統合する。mainを既定ブランチとする。初回の空リポジトリ以外は上書きしない。
2. 第3弾の統合ZIPを展開し、画像・文章の公開可否を確認してから追加する。画像は [素材確認表](media_review.md) を参照。PublicリポジトリはPagesが無効でもファイルや履歴が公開されることに注意。
3. Actionsでデータ検証と日英の全ページの実ビルドを確認する。第3弾には第1・第2弾の全ファイルが含まれる。
4. Settings > Pages > Build and deployment > Source を GitHub Actions に設定。
5. Settings > Secrets and variables > Actions > Variables でリポジトリ変数 `PAGES_ENABLED=true` を設定する。公開対象の承認後に実施。
6. Actionsで手動実行するか、mainへのマージで公開する。公開URLを確認。
7. Rulesets / Branch protection で mainへの直接pushを制限し、PRと教員の承認、buildチェックを必須化する。教員承認を保証するには適切なチームとCODEOWNERSを実アカウント確認後に設定する。設定可能なルールはOrganization契約・権限による。

公開は main の push、手動実行、年始の再ビルド（直近5年フィルターの更新）のみ。PRは検証のみ。Hugoの版とSHA256は同時に変更する。Actionsメジャー版は公式例に準拠し、更新時に確認する。デプロイ時に必要な権限はdeployジョブに限定。

管理者を複数名確保し、定期的に別媒体へGitリポジトリのバックアップを取る。公開データの誤りはPRで訂正。機密情報を誤公開した場合は、単純な削除コミットでは履歴から消えないため、管理者に直ちに連絡する。

参考:
- https://gohugo.io/host-and-deploy/deploy-to-github-pages/
- https://gohugo.io/configuration/languages/
- https://gohugo.io/templates/lookup-order/
- https://github.com/gohugoio/hugo/releases/tag/v0.170.1

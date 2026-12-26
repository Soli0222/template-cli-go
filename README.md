# __APP_NAME__

`__REPOSITORY__` の Go CLI。

## 作成後

1. `Initialize repository` が成功し、module path・バイナリ名と初期化 workflow の削除を確認する。起動しなければ Actions から手動実行する。
2. `gh repo edit __REPOSITORY__ --add-topic repo-baseline` で集中管理に参加する。テンプレートそのものには topic を付けない。
3. `go test -race ./...` と CI の成功を確認する。`go run . --help`、`go run . version` で起動できる。

Conventional Commits から repo-baseline が release PR を日次作成し、CI 成功後に週次マージする。App 鍵は不要。Release 作成後の同じ run で GoReleaser が Linux / macOS / Windows 向けの amd64 / arm64 バイナリを公開する。

再公開は `Release` の手動実行で既存の公開済み `tag` を指定する。Homebrew など他リポジトリへの公開は含まない。

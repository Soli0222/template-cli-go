# __APP_NAME__

`__REPOSITORY__` の Go CLI。

## 作成後

1. `Initialize repository` が成功し、module path・バイナリ名と初期化 workflow の削除を確認する。起動しなければ Actions から手動実行する。
2. `gh repo edit __REPOSITORY__ --add-topic repo-baseline` で集中管理に参加する。テンプレートそのものには topic を付けない。
3. ローカル QA と CI の成功を確認し、Conventional Commits で開発する。

Conventional Commits から repo-baseline が release PR を日次作成し、CI 成功後に週次マージする。App 鍵は不要。Release 作成後の同じ run で GoReleaser が Linux / macOS / Windows 向けの amd64 / arm64 バイナリを公開する。

再公開は `Release` の手動実行で既存の公開済み `tag` を指定する。Homebrew など他リポジトリへの公開は含まない。

## ローカル QA

初期化済みリポジトリのルートで実行する。`go.mod` に記載したバージョンの Go があれば、GitHub 認証、実データ、環境変数は不要。

```sh
go run . --help
go run . version
go test ./...
```

`--help` は使い方を表示し、`version` はローカル実行時に `dev` を表示する。テストが成功すると終了コード 0 になる。停止するサービスはない。

テンプレートまたは初期化前のリポジトリでは、Python 3 と Git を使って initializer を検証する。

```sh
python3 .github/template/test_init.py
```

テストは一時ディレクトリだけで展開し、成功時に `OK` を表示する。生成先では初期化後にこのテストファイルは削除される。

[Lefthook](https://lefthook.dev/installation/) を使う場合は、初期化とインストールの後に `lefthook install` を一度実行する。変更をステージした状態なら `lefthook run pre-commit` でもコミット前のテストを実行できる。

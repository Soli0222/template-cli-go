# AGENTS.md

## プロジェクト概要

Go CLI の最小構成。CI、Renovate、GitHub Release と GoReleaser の設定を持つ。

## 設計境界

- 利用手順は [README.md](README.md)、検証の定義は [CI](.github/workflows/ci.yaml) と [Go の lint 設定](.golangci.yml) が正本。
- initializer がある場合、生成先のプレースホルダー置換と初期化ファイルの削除を担当する。元テンプレートでは何もしない。生成時も `.github/workflows/` は書き換えず、`init.yaml` のみ削除する。
- CLI の入口は `main.go`、バイナリの公開設定は `.goreleaser.yaml`。公開済みの reusable workflow 参照を変更する場合は、呼び出し契約を確認する。

## 検証

- `go mod tidy -diff`: モジュール定義に差分がないことを検証する。
- `golangci-lint config verify`、`golangci-lint fmt --diff`、`golangci-lint run`: CI と同じ v2.16.0 で設定、整形、lint を検証する。
- `go test -race -coverprofile=coverage.out ./...` と `go tool cover -func=coverage.out`: race を検査し、カバレッジを表示する。閾値は設定しない。
- `go build ./...` と `goreleaser check`: ビルドとリリース設定を検証する。
- initializer がある場合は `python3 .github/template/test_init.py` も実行する。生成先への置換、元テンプレートの非改変、残存 workflow のバイト一致を検証する。

## 外部認証なしのローカル QA

[README のローカル QA 手順](README.md#ローカル-qa)を使う。GitHub トークンや実データは不要。

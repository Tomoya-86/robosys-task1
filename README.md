# pwgen

標準入力から1行ごとに指定された条件を読み取り、条件に合ったパスワードを生成して標準出力へ出力するコマンドラインツールです。

## 概要

標準入力（`sys.stdin`）からパスワードの文字数や文字種条件を1行ずつ受け取り、暗号論的擬似乱数（`secrets`）を用いてパスワードを生成し、標準出力（`sys.stdout`）へ1行ずつ出力します。パイプ処理と組み合わせて利用できます。エラーメッセージは標準エラー出力（`sys.stderr`）へ出力されます。

## 動作環境

* OS: Linux（Ubuntu / WSL 推奨）
* Python: 3.10

## インストールと実行方法

リポジトリを取得し、実行権限を確認して実行します。

```bash
$ git clone https://github.com/Tomoya-86/robosys-task1.git
$ cd robosys-task1
$ chmod +x pwgen

# robosys-task1
# Passwd Gen

指定した条件（文字数）に合わせて安全なパスワードを生成するコマンドラインツールです。

## 概要
Linuxの標準出力に対応しており、他のコマンドと組み合わせて（パイプで繋いで）利用することができます。

## 動作環境
- Python 3.10以上
- Ubuntu / WSL 等の Linux環境

## インストール・実行方法

リポジトリをクローンした後、以下のように実行します。

```bash
# デフォルト（12文字）のパスワードを生成
python3 passwd_gen/passwd_gen.py

# 文字数を指定して生成（例: 16文字）
python3 passwd_gen/passwd_gen.py 16

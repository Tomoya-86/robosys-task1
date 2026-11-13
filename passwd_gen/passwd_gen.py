#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

import sys
import random
import string

def main():
    # 引数から文字数を指定できるようにする（デフォルトは12文字）
    length = 12
    if len(sys.argv) > 1:
        try:
            length = int(sys.argv[1])
            if length < 4:
                print("Error: Password length must be at least 4.", file=sys.stderr)
                sys.exit(1)
        except ValueError:
            print("Error: Invalid length argument. Please specify an integer.", file=sys.stderr)
            sys.exit(1)

    # パスワードに使用する文字セット（英大文字・小文字・数字・記号）
    chars = string.ascii_letters + string.digits + string.punctuation
    
    # パスワード生成
    password = "".join(random.choice(chars) for _ in range(length))
    
    # 標準出力に生成されたパスワードのみを出力（余計なメッセージは出さない）
    sys.stdout.write(password + "\n")

if __name__ == '__main__':
    main()

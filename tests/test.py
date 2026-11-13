# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

import subprocess
import unittest

class TestPasswdGen(unittest.TestCase):
    def test_default_length(self):
        # デフォルト（12文字）のテスト
        cmd = ["python3", "passwd_gen/passwd_gen.py"]
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        self.assertEqual(result.returncode, 0)
        # 改行を除いたパスワードの長さが12文字であること
        output = result.stdout.decode().strip()
        self.assertEqual(len(output), 12)

    def test_custom_length(self):
        # 16文字指定のテスト
        cmd = ["python3", "passwd_gen/passwd_gen.py", "16"]
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        self.assertEqual(result.returncode, 0)
        output = result.stdout.decode().strip()
        self.assertEqual(len(output), 16)

    def test_invalid_length(self):
        # 異常系：数字以外の引数を渡した場合にエラーになるか
        cmd = ["python3", "passwd_gen/passwd_gen.py", "abc"]
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        self.assertEqual(result.returncode, 1)

if __name__ == '__main__':
    unittest.main()


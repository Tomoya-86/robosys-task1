# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

import subprocess
import unittest


class TestPwgen(unittest.TestCase):
    def test_single_line_default_length(self):
        proc = subprocess.run(
            ["./pwgen"],
            input="12\n",
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0)
        lines = proc.stdout.splitlines()
        self.assertEqual(len(lines), 1)
        self.assertEqual(len(lines[0]), 12)
        self.assertEqual(proc.stderr, "")

    def test_multiple_lines_and_no_ambiguous(self):
        stdin_text = "10 lower digit\n16 lower upper digit no-ambiguous\n"
        proc = subprocess.run(
            ["./pwgen"],
            input=stdin_text,
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0)
        lines = proc.stdout.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertEqual(len(lines[0]), 10)
        self.assertEqual(len(lines[1]), 16)
        for ch in "0O1lI":
            self.assertNotIn(ch, lines[1])

    def test_invalid_length_returns_error(self):
        proc = subprocess.run(
            ["./pwgen"],
            input="bad\n",
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, "")
        self.assertIn("Error:", proc.stderr)

    def test_too_short_length_returns_error(self):
        proc = subprocess.run(
            ["./pwgen"],
            input="2\n",
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("Error:", proc.stderr)


if __name__ == "__main__":
    unittest.main()

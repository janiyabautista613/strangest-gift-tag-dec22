# SPDX-License-Identifier: MIT
"""Validation tests for the gift-tag entry gate (1-120 UTF-8 chars)."""

import unittest

from main import LINE, MAX_CHARS, validate


class TestGiftTag(unittest.TestCase):
    def test_within_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), MAX_CHARS)

    def test_not_blank_and_single_line(self):
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)

    def test_reads_as_a_gift_tag(self):
        self.assertTrue(LINE.startswith("To:"))
        self.assertIn("From:", LINE)

    def test_validate_accepts_entry(self):
        self.assertEqual(validate(LINE), LINE)

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            validate("x" * (MAX_CHARS + 1))

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            validate("   ")


if __name__ == "__main__":
    unittest.main()

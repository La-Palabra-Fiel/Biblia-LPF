import unittest

from build import readable_chapters


class ReadableChaptersTest(unittest.TestCase):
    def test_single_chapter_letter_does_not_require_a_chapter_heading(self) -> None:
        text = """### 1:1

Pablo, prisionero de Cristo Jesús.

### 1:2

Gracia y paz para ustedes.
"""

        self.assertEqual(
            readable_chapters(text),
            [
                {
                    "chapter": 1,
                    "verses": [
                        {"verse": 1, "text": "Pablo, prisionero de Cristo Jesús."},
                        {"verse": 2, "text": "Gracia y paz para ustedes."},
                    ],
                }
            ],
        )


if __name__ == "__main__":
    unittest.main()

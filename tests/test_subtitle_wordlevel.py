"""Word highlighting in SRT exports, without the speech model."""

import unittest
from types import SimpleNamespace

from app.abus_subtitle import get_srt_wordlevel


def marked(text):
    return f'<font color="#0e556a"><b><u>{text}</u></b></font>'


def segment(text, *tokens):
    return {"text": text, "words": [
        SimpleNamespace(word=token, start=i, end=i + 1)
        for i, token in enumerate(tokens)
    ]}


class WordHighlightTests(unittest.TestCase):
    def test_only_the_current_occurrence_is_marked(self):
        output = get_srt_wordlevel([segment("go go going", " go", " go", " going")])
        self.assertEqual(output, (
            f"1\n00:00:00,000 --> 00:00:01,000\n{marked('go')} go going\n\n"
            f"2\n00:00:01,000 --> 00:00:02,000\ngo {marked('go')} going\n\n"
            f"3\n00:00:02,000 --> 00:00:03,000\ngo go {marked('going')}\n\n"
        ))

    def test_adjacent_words_and_each_new_segment(self):
        output = get_srt_wordlevel([segment("看看", "看", "看"), segment("看看", "看看")])
        self.assertEqual(output.splitlines()[2::4], [marked("看") + "看", "看" + marked("看"), marked("看看")])

    def test_unmatched_and_blank_tokens_leave_the_line_intact(self):
        output = get_srt_wordlevel([segment("one two", "one", " ", "absent", " two")])
        self.assertEqual(output.splitlines()[2::4], [
            marked("one") + " two", "one two", "one two", "one " + marked("two")
        ])

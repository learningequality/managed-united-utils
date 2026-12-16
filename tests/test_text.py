from managed_united_utils.text import slugify
from managed_united_utils.text import truncate
from managed_united_utils.text import word_count


def test_slugify_strips_accents_and_punctuation():
    assert slugify("Café — Menu!") == "cafe-menu"


def test_word_count_splits_on_whitespace():
    assert word_count("one  two\nthree") == 3


def test_truncate_keeps_short_text():
    assert truncate("short", 10) == "short"


def test_truncate_adds_ellipsis_within_limit():
    assert truncate("a long sentence here", 10) == "a long se…"

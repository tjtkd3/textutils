from textutils import slugify


def test_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_extra_whitespace():
    assert slugify("  Hello   World  ") == "hello-world"


def test_already_slug():
    assert slugify("already-a-slug") == "already-a-slug"


def test_leading_trailing_punctuation():
    assert slugify("--Hello World--") == "hello-world"


def test_numbers_are_kept():
    assert slugify("Top 10 Tips") == "top-10-tips"

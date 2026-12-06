import pytest
from text_stats import normalize, count, top_words, avg_word_length


# ---------- normalize ----------
def test_normalize_lowercase_and_punctuation():
    assert normalize("Hi, HI!") == ["hi", "hi"]


def test_normalize_empty_text():
    assert normalize("") == []


def test_normalize_only_punctuation():
    assert normalize("...") == []


def test_normalize_rejects_non_string():
    with pytest.raises(TypeError):
        normalize(123)


# ---------- count ----------
def test_count():
    assert count(["a", "a", "b"]) == {"a": 2, "b": 1}


def test_count_empty_list():
    assert count([]) == {}


# ---------- top_words ----------
def test_top_two():
    counts = {"the": 4, "cat": 3, "saw": 2}
    assert top_words(counts, 2) == [("the", 4), ("cat", 3)]


def test_tie_is_alphabetical():
    counts = {"b": 2, "a": 2, "c": 1}
    assert top_words(counts, 3) == [("a", 2), ("b", 2), ("c", 1)]


def test_top_words_rejects_bad_n():
    with pytest.raises(ValueError):
        top_words({"a": 1}, 0)


# ---------- avg_word_length ----------
@pytest.mark.parametrize("words, expected", [
    (["cat", "dog"], 3.0),
    (["a", "abc"], 2.0),
    ([], 0.0),
])
def test_avg_word_length(words, expected):
    assert avg_word_length(words) == expected
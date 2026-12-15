import random

import pytest

from strsearch import boyer_moore, kmp, naive, rabin_karp

ALGORITHMS = (naive, kmp, rabin_karp, boyer_moore)


def test_all_algorithms_agree_with_str_find():
    rng = random.Random(0)
    alphabet = "ab"
    for _ in range(300):
        text = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 40)))
        pattern = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 5)))
        expected = text.find(pattern)
        for algorithm in ALGORITHMS:
            assert algorithm(text, pattern) == expected, (algorithm.__name__, text, pattern)


def test_empty_pattern_matches_at_zero():
    for algorithm in ALGORITHMS:
        assert algorithm("anything", "") == 0
        assert algorithm("", "") == 0


def test_pattern_longer_than_text():
    for algorithm in ALGORITHMS:
        assert algorithm("short", "much longer pattern") == -1


def test_first_occurrence_is_returned():
    for algorithm in ALGORITHMS:
        assert algorithm("abcabcabc", "abc") == 0
        assert algorithm("xyzababc", "abc") == 5
        assert algorithm("aaaaab", "aab") == 3


def test_overlapping_candidates():
    for algorithm in ALGORITHMS:
        assert algorithm("aaabaaaab", "aaab") == 0
        assert algorithm("baaaa", "aaaa") == 1


def test_hash_collisions_do_not_produce_wrong_answers():
    # force a small modulus so collisions are common, then check the verification step saves us
    text = "ab" * 50 + "needle"
    assert rabin_karp(text, "needle", modulus=7) == text.find("needle")
    assert rabin_karp("aaaaaaab", "aab", modulus=5) == 5


def test_boyer_moore_skips_on_a_missing_character():
    text = "z" * 1000 + "needle"
    assert boyer_moore(text, "needle") == 1000


def test_validation_of_types():
    for algorithm in ALGORITHMS:
        with pytest.raises(TypeError):
            algorithm(None, "a")
        with pytest.raises(TypeError):
            algorithm("abc", None)

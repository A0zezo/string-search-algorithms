"""Four substring searches: naive, KMP, Rabin-Karp and Boyer-Moore (bad character rule).

Each returns the index of the first occurrence, or -1. They exist here to be compared: the naive
version is the baseline, KMP never re-reads text, Rabin-Karp compares hashes before characters, and
Boyer-Moore skips ahead using the character that broke the match.
"""
from __future__ import annotations


def _check(text, pattern):
    if not isinstance(text, str) or not isinstance(pattern, str):
        raise TypeError("text and pattern must both be strings")


def naive(text: str, pattern: str) -> int:
    _check(text, pattern)
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            return i
    return -1


def _prefix_function(pattern: str) -> list[int]:
    table = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            table[i] = length
            i += 1
        elif length:
            length = table[length - 1]
        else:
            table[i] = 0
            i += 1
    return table


def kmp(text: str, pattern: str) -> int:
    _check(text, pattern)
    if not pattern:
        return 0
    table = _prefix_function(pattern)
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j
        elif j:
            j = table[j - 1]
        else:
            i += 1
    return -1


def rabin_karp(text: str, pattern: str, base: int = 256, modulus: int = 1_000_000_007) -> int:
    _check(text, pattern)
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    if m > n:
        return -1
    high = pow(base, m - 1, modulus)
    pattern_hash = 0
    window_hash = 0
    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % modulus
        window_hash = (window_hash * base + ord(text[i])) % modulus
    for start in range(n - m + 1):
        if window_hash == pattern_hash and text[start:start + m] == pattern:
            return start
        if start < n - m:
            window_hash = ((window_hash - ord(text[start]) * high) * base
                           + ord(text[start + m])) % modulus
    return -1


def boyer_moore(text: str, pattern: str) -> int:
    """Boyer-Moore with the bad character rule only (no good suffix table)."""
    _check(text, pattern)
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    if m > n:
        return -1
    last = {}
    for index, char in enumerate(pattern):
        last[char] = index
    start = 0
    while start <= n - m:
        position = m - 1
        while position >= 0 and pattern[position] == text[start + position]:
            position -= 1
        if position < 0:
            return start
        shift = position - last.get(text[start + position], -1)
        start += max(1, shift)
    return -1

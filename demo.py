"""Four substring searches on three kinds of text."""
import random
import time

from strsearch import boyer_moore, kmp, naive, rabin_karp
from strsearch.search import _prefix_function

ALGORITHMS = [("naive", naive), ("kmp", kmp), ("rabin-karp", rabin_karp), ("boyer-moore", boyer_moore)]

rng = random.Random(0)
dna = "".join(rng.choice("acgt") for _ in range(200000))
words = "the quick brown fox jumps over the lazy dog and keeps running through the field ".split()
english = " ".join(rng.choice(words) for _ in range(40000))

cases = [
    ("DNA, 32-char pattern, absent", dna, "acgtacgtacgtacgtacgtacgtacgtacgt"),
    ("DNA, 6-char pattern, present", dna, dna[100000:100006]),
    ("English, short word, absent", english, "zebra"),
    ("English, 60-char phrase", english, english[50000:50060]),
]

print(f"{'case':<32}{'naive':>9}{'kmp':>9}{'rabin-karp':>12}{'boyer-moore':>13}{'found':>8}")
for label, text, pattern in cases:
    times, positions = [], []
    for name, algorithm in ALGORITHMS:
        t0 = time.perf_counter()
        position = algorithm(text, pattern)
        times.append((time.perf_counter() - t0) * 1000)
        positions.append(position)
    assert len(set(positions)) == 1, (label, positions)
    print(f"{label:<32}{times[0]:>9.1f}{times[1]:>9.1f}{times[2]:>12.1f}{times[3]:>13.1f}"
          f"{positions[0]:>8}")

print()
print("worst case for the naive scan: one repeated character, pattern almost matching")
text = "a" * 100000 + "b"
pattern = "a" * 200 + "b"
print(f"{'algorithm':<14}{'ms':>9}   position")
for name, algorithm in ALGORITHMS:
    t0 = time.perf_counter()
    position = algorithm(text, pattern)
    elapsed = (time.perf_counter() - t0) * 1000
    print(f"{name:<14}{elapsed:>9.1f}   {position}")

print()
print("KMP prefix table for a pattern with a long border")
pattern = "abababac"
print(f"  {pattern!r}: {_prefix_function(pattern)}")

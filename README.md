# string-search-algorithms

Four substring searches side by side: naive, KMP, Rabin-Karp and Boyer-Moore with the bad character
rule. All return the index of the first occurrence, and the demo measures them on DNA, English text
and the adversarial case that makes the naive scan quadratic.

## Layout

```
strsearch/search.py  naive, kmp (with the prefix table), rabin_karp, boyer_moore
tests/test_search.py 8 tests, including 300 random cases checked against str.find
demo.py             the runs whose output is below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
case                                naive      kmp  rabin-karp  boyer-moore   found
DNA, 32-char pattern, absent         17.5     19.9        42.3         29.0      -1
DNA, 6-char pattern, present          0.0      0.0         0.0          0.0      68
English, short word, absent          14.0     14.8        46.6         10.0      -1
English, 60-char phrase               6.9      3.5        10.6          0.5   50000

worst case for the naive scan: one repeated character, pattern almost matching
algorithm            ms   position
naive            1065.1   99800
kmp                16.3   99800
rabin-karp         21.9   99800
boyer-moore        20.0   99800

KMP prefix table for a pattern with a long border
  'abababac': [0, 0, 1, 2, 3, 4, 5, 0]
```

`python -m pytest -q`:

```
8 passed in 0.01s
```

## What the numbers say

- On 200,000 characters of DNA with an absent 32-character pattern, naive takes 17.5 ms, KMP 19.9 ms,
  Rabin-Karp 42.3 ms and Boyer-Moore 29.0 ms. On random text the naive scan is competitive because
  mismatches happen on the first character.
- The adversarial case separates them: one repeated character with a pattern that nearly matches at
  every position costs the naive scan 1,065 ms against 16.3 ms for KMP, 21.9 ms for Rabin-Karp and
  20.0 ms for Boyer-Moore.
- Boyer-Moore wins on long patterns in natural text: 0.5 ms for a 60-character phrase against 6.9 ms
  naive and 3.5 ms KMP, because each mismatch lets it skip a whole pattern length.
- Rabin-Karp is the slowest in every case here. Hashing every window is not free, and its advantage
  would show on multi-pattern search, which this repo does not implement.

## Limits

- First occurrence only, not all matches, and no overlapping-match counting.
- Boyer-Moore has the bad character rule only. The good suffix rule is what makes it fast on
  repetitive patterns, and it is missing.
- Rabin-Karp's modulus is fixed; a caller passing a tiny modulus gets many hash collisions, which the
  character check catches but at a cost.
- Pure Python character loops throughout, so absolute numbers say more about Python than about the
  algorithms.

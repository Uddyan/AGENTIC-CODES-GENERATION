
"""
KMP Algorithm (Knuth-Morris-Pratt Algorithm)

Description:
The KMP algorithm is an efficient string-searching algorithm used to find occurrences of a "pattern" (P) within a "text" (T). It optimizes the naive string matching approach by avoiding re-examining text characters that have already been matched implicitly. This is achieved by pre-processing the pattern to create an auxiliary array, often called the "Longest Proper Prefix Suffix" (LPS) array or "failure function".

KMP Algorithm Logic:

1.  **LPS Array (Longest Proper Prefix Suffix) Pre-processing:**
    *   The LPS array for a pattern `P` of length `m` stores at each index `i` the length of the longest proper prefix of `P[0...i]` that is also a suffix of `P[0...i]`.
    *   A "proper prefix" means any prefix of a string except the string itself.
    *   Example: For pattern "ABABCABAB":
        *   "A": LPS is 0 (no proper prefix is also a suffix)
        *   "AB": LPS is 0
        *   "ABA": LPS is 1 ("A")
        *   "ABAB": LPS is 2 ("AB")
        *   "ABABC": LPS is 0
        *   "ABabca": LPS is 1 ("A")
        *   "ABABCAB": LPS is 2 ("AB")
        *   "ABABCABA": LPS is 3 ("ABA")
        *   "ABABCABAB": LPS is 4 ("ABAB")
    *   The LPS array helps to determine how much to shift the pattern when a mismatch occurs, based on the already matched part of the pattern. If a mismatch occurs at `P[j]` after `P[0...j-1]` has matched, and `LPS[j-1]` is `k`, it means that the prefix `P[0...k-1]` is identical to the suffix `P[j-k...j-1]`. Thus, we can align `P[k]` with the current text character `T[i]` and continue matching from `P[k]`, effectively "shifting" the pattern by `j - k` positions.

2.  **Pattern Searching:**
    *   Two pointers are used: `i` for traversing the text and `j` for traversing the pattern.
    *   If `text[i]` matches `pattern[j]`, both pointers are incremented.
    *   If `j` reaches the length of the pattern, it means a match is found. The starting index of the match in the text is `i - j`. After a match, to find further occurrences, `j` is updated to `LPS[j-1]`.
    *   If a mismatch occurs (`text[i]` != `pattern[j]`):
        *   If `j` is not 0, it means we have matched some characters. We shift the pattern by setting `j = LPS[j-1]`.
        *   If `j` is 0, it means the first character of the pattern did not match `text[i]`. So, we simply increment `i` to move to the next character in the text.

Dry Run Code Example (Conceptual Python):

```python
def compute_lps_array(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of the previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return []
    if n == 0 or m > n:
        return []

    lps = compute_lps_array(pattern)
    occurrences = []

    i = 0  # index for text
    j = 0  # index for pattern

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == m:
            occurrences.append(i - j)
            j = lps[j - 1]  # To find next occurrences
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return occurrences

# Dry Run Example:
text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

print(f"Text: {text}")
print(f"Pattern: {pattern}")

# Step 1: Compute LPS Array for 'ABABCABAB'
# LPS Array: [0, 0, 1, 2, 0, 1, 2, 3, 4]
# Explained above in the description section.

# Step 2: Search in Text
# Initialize i=0 (text pointer), j=0 (pattern pointer)
# LPS array: [0, 0, 1, 2, 0, 1, 2, 3, 4]

# Iteration | i | j | Text[i] | Pattern[j] | Match? | Action/Reason
# ---------|---|---|---------|------------|--------|----------------------------------------------------------
# 1        | 0 | 0 | A       | A          | Yes    | i++, j++ => i=1, j=1
# 2        | 1 | 1 | B       | B          | Yes    | i++, j++ => i=2, j=2
# 3        | 2 | 2 | A       | A          | Yes    | i++, j++ => i=3, j=3
# 4        | 3 | 3 | B       | B          | Yes    | i++, j++ => i=4, j=4
# 5        | 4 | 4 | D       | C          | No     | j != 0. j = LPS[j-1] = LPS[3] = 2 => j=2. (Pattern shifts)
# 6        | 4 | 2 | D       | A          | No     | j != 0. j = LPS[j-1] = LPS[1] = 0 => j=0. (Pattern shifts)
# 7        | 4 | 0 | D       | A          | No     | j == 0. i++ => i=5
# 8        | 5 | 0 | A       | A          | Yes    | i++, j++ => i=6, j=1
# 9        | 6 | 1 | B       | B          | Yes    | i++, j++ => i=7, j=2
# 10       | 7 | 2 | A       | A          | Yes    | i++, j++ => i=8, j=3
# 11       | 8 | 3 | C       | B          | No     | j != 0. j = LPS[j-1] = LPS[2] = 1 => j=1. (Pattern shifts)
# 12       | 8 | 1 | C       | B          | No     | j != 0. j = LPS[j-1] = LPS[0] = 0 => j=0. (Pattern shifts)
# 13       | 8 | 0 | C       | A          | No     | j == 0. i++ => i=9
# 14       | 9 | 0 | D       | A          | No     | j == 0. i++ => i=10
# 15       | 10| 0 | A       | A          | Yes    | i++, j++ => i=11, j=1
# 16       | 11| 1 | B       | B          | Yes    | i++, j++ => i=12, j=2
# 17       | 12| 2 | A       | A          | Yes    | i++, j++ => i=13, j=3
# 18       | 13| 3 | B       | B          | Yes    | i++, j++ => i=14, j=4
# 19       | 14| 4 | C       | C          | Yes    | i++, j++ => i=15, j=5
# 20       | 15| 5 | A       | A          | Yes    | i++, j++ => i=16, j=6
# 21       | 16| 6 | B       | B          | Yes    | i++, j++ => i=17, j=7
# 22       | 17| 7 | A       | A          | Yes    | i++, j++ => i=18, j=8
# 23       | 18| 8 | B       | B          | Yes    | i++, j++ => i=19, j=9
# 24       | 19| 9 | (End of Text)|(End of Pattern)| Match! | Pattern found at index (i-j) = 19-9 = 10.
#                                                 |        | Reset j = LPS[j-1] = LPS[8] = 4 => j=4
# 25       | 19| 4 | (End of Text)| -          |        | Loop ends as i (19) is no longer < n (19).

# Result: Pattern "ABABCABAB" found at index 10.
```

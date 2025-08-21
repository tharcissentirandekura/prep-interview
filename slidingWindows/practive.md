README: Sliding Window Pattern (Learning Notes)

1. Motivation
- Avoid recomputing work on every contiguous slice.
- Turn O(n * k) brute force into O(n).
- Works on arrays, strings, streams when question involves contiguous segment + extremum/constraint.

2. Core Idea
Window = contiguous interval [L, R].
Move edges instead of recalculating entire slice.
Maintain incremental state (sum, counts, frequency map, set, last indices, etc.).

3. Two Flavors
A. Fixed-size (width = k): Grow first k, then slide by removing left, adding right.
B. Variable-size: Expand right; shrink left while constraint violated; answer uses valid window after shrink.

4. Fixed-Size Template (Pseudo)
window_state = empty
best = init
for r in indices:
    add element[r] to window_state
    if r >= k:
        remove element[r - k] from window_state
    update best from window_state

5. Variable-Size Template (Pseudo)
l = 0
window_state = empty
best = init
for r in indices:
    add element[r] to window_state
    while constraint violated by window_state:
        remove element[l] from window_state
        l += 1
    update best using current window [l, r]

6. Recognizing Which Template
- Fixed size explicitly given (e.g., "every subarray of length k").
- Variable size when asked for min/max length meeting a condition, or longest substring with property.

7. Common Problem Patterns
- Max / average sum of size k (fixed).
- Minimum length subarray with sum >= target (variable, shrink on sum >= target).
- Longest substring without repeating chars (variable, shrink/advance left past duplicate).
- Longest substring with at most K distinct (variable, track distinct count).
- Count subarrays with at most / exactly K distinct.
- Anagram / permutation inclusion (fixed or variable with frequency match).
- Number of subarrays with sum property (sometimes prefix sums instead).

8. State Choices
- Sums: running_sum.
- Distinct counts: hashmap freq + size.
- Duplicates in string: last_index map OR freq + while freq[ch] > 1.
- Anagram check: freq_window vs freq_target (track matches count).

9. At Most K Distinct (Counting Subarrays) (Pseudo)
freq = {}
l = 0
ans = 0
for r in indices:
    freq[x_r]++
    while size(freq) > K:
        freq[x_l]--
        if freq[x_l] == 0: delete
        l++
    ans += (r - l + 1)   # all windows ending at r that are valid
return ans

10. Exactly K Distinct Trick
exactlyK(nums, K) = atMost(nums, K) - atMost(nums, K - 1)

11. Longest Substring Without Repeating (Last Index Trick) (Pseudo)
last = {}
l = 0
best = 0
for r, ch in enumerate(s):
    if ch in last AND last[ch] >= l:
        l = last[ch] + 1
    last[ch] = r
    best = max(best, r - l + 1)
return best

12. Minimum Length Subarray With Sum >= Target (Pseudo)
l = 0
total = 0
best = INF
for r in indices:
    total += nums[r]
    while total >= target:
        best = min(best, r - l + 1)
        total -= nums[l]
        l += 1
return 0 if best == INF else best

13. Mental Checklist
1. Is requirement over contiguous segment? If no, abort sliding window.
2. Fixed or variable?
3. What invariant must hold after each iteration or shrink?
4. What O(1) state updates are needed when adding/removing edges?
5. When to record answer (before or after shrink loop)?
6. Will each index enter/exit window at most once (=> O(n))?

14. Pitfalls
- Forgetting shrink loop => constraint not enforced.
- Updating answer before constraint satisfied.
- Off-by-one removing the element that leaves window.
- Not deleting zero-count entries (distinct count inflation).
- Expensive operations inside while shrink loop.

15. Complexity
- Fixed: O(n) time, O(1) or O(k) space.
- Variable: O(n) time if each element added/removed once.
- Watch for hidden O(n) ops inside loops (e.g., recalculating sum from scratch).

16. Practice Set
1. Max sum subarray of size k.
2. Min length subarray sum >= target.
3. Longest substring with at most K distinct.
4. Longest substring without repeating.
5. Count subarrays with exactly K distinct.
6. Check if string contains permutation of pattern.
7. Number of subarrays with K odd numbers.

17. Condensed Skeletons
Fixed:
for r:
    add(r)
    if r >= k: remove(r-k)
    record()

Variable:
l = 0
for r:
    add(r)
    while violates(): remove(l); l++
    record()

18. Strategy Summary
Translate problem text -> contiguous? -> choose template -> define state + violation condition -> implement add/remove -> place answer update after invariants hold.

End.

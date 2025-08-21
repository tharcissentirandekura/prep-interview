# Sliding Window Pattern - Learning Notes

A comprehensive guide to mastering the sliding window technique for solving array and string problems efficiently.

## 🎯 Motivation

- **Avoid recomputing work** on every contiguous slice
- Transform **O(n × k)** brute force solutions into **O(n)**
- Perfect for arrays, strings, and streams involving contiguous segments with constraints or extremum conditions

## 💡 Core Concept

A **window** represents a contiguous interval `[L, R]`. Instead of recalculating the entire slice:
- Move window edges incrementally
- Maintain state (sum, counts, frequency maps, sets, indices, etc.)

## 🔧 Two Main Approaches

### A. Fixed-Size Windows (width = k)
1. Grow window to size k
2. Slide by removing left element and adding right element

### B. Variable-Size Windows
1. Expand right boundary
2. Shrink left boundary while constraint is violated
3. Record answer after achieving valid window state

## 📋 Templates

### Fixed-Size Template
```
ALGORITHM FixedWindow(array, k):
    window_state ← initialize_state()
    best ← initial_value
    
    FOR r FROM 0 TO length(array) - 1:
        // Add right element
        add_to_window(array[r], window_state)
        
        // Remove left element when window exceeds size k
        IF r >= k THEN:
            remove_from_window(array[r - k], window_state)
        
        // Update result
        best ← update_best(best, window_state)
    
    RETURN best
```

### Variable-Size Template
```
ALGORITHM VariableWindow(array):
    l ← 0
    window_state ← initialize_state()
    best ← initial_value
    
    FOR r FROM 0 TO length(array) - 1:
        // Expand window
        add_to_window(array[r], window_state)
        
        // Shrink window while constraint violated
        WHILE is_constraint_violated(window_state):
            remove_from_window(array[l], window_state)
            l ← l + 1
        
        // Update result with valid window [l, r]
        best ← update_best(best, l, r, window_state)
    
    RETURN best
```

## 🎯 Pattern Recognition

| Problem Type | Template | Key Indicator |
|--------------|----------|---------------|
| **Fixed Size** | Fixed-Size | Explicit size given (e.g., "subarray of length k") |
| **Variable Size** | Variable-Size | Min/max length with condition, "longest substring with property" |

## 🔍 Common Problem Patterns

- ✅ **Maximum/average sum of size k** (fixed)
- ✅ **Minimum length subarray with sum ≥ target** (variable)
- ✅ **Longest substring without repeating characters** (variable)
- ✅ **Longest substring with at most K distinct characters** (variable)
- ✅ **Count subarrays with exactly K distinct elements**
- ✅ **Anagram/permutation matching** (fixed or variable)
- ✅ **Subarrays with specific sum properties**

## 🗂️ State Management Strategies

| Use Case | State Structure |
|----------|-----------------|
| **Sums** | `running_sum` |
| **Distinct counts** | `HashMap<element, frequency>` |
| **Duplicates** | `last_index_map` or frequency counter |
| **Anagram check** | Compare frequency maps |

## 💫 Advanced Techniques

### At Most K Distinct (Counting Subarrays)
```
ALGORITHM AtMostKDistinct(nums, k):
    freq ← empty HashMap
    l ← 0
    ans ← 0
    
    FOR r FROM 0 TO length(nums) - 1:
        // Expand window
        freq[nums[r]] ← freq[nums[r]] + 1
        
        // Shrink while too many distinct
        WHILE size(freq) > k:
            freq[nums[l]] ← freq[nums[l]] - 1
            IF freq[nums[l]] = 0 THEN:
                remove nums[l] from freq
            l ← l + 1
        
        // All subarrays ending at r are valid
        ans ← ans + (r - l + 1)
    
    RETURN ans
```

### Exactly K Distinct Trick
```
ALGORITHM ExactlyKDistinct(nums, k):
    RETURN AtMostKDistinct(nums, k) - AtMostKDistinct(nums, k - 1)
```

### Longest Substring Without Repeating (Optimized)
```
ALGORITHM LongestUniqueSubstring(s):
    last_seen ← empty HashMap
    l ← 0
    max_len ← 0
    
    FOR r FROM 0 TO length(s) - 1:
        char ← s[r]
        IF char IN last_seen AND last_seen[char] >= l THEN:
            l ← last_seen[char] + 1
        
        last_seen[char] ← r
        max_len ← max(max_len, r - l + 1)
    
    RETURN max_len
```

## ✅ Mental Checklist

1. **Contiguous requirement?** If no, sliding window won't work
2. **Fixed or variable size?** Choose appropriate template
3. **What invariant must hold?** Define constraint clearly
4. **O(1) state updates?** Ensure add/remove operations are efficient
5. **When to record answer?** Before or after constraint satisfaction
6. **Linear complexity?** Each element should enter/exit window at most once

## ⚠️ Common Pitfalls

- 🚫 Forgetting shrink loop → constraint not enforced
- 🚫 Recording answer before constraint is satisfied
- 🚫 Off-by-one errors in element removal
- 🚫 Not cleaning up zero-count entries (inflates distinct counts)
- 🚫 Expensive operations inside shrink loops

## 📊 Complexity Analysis

| Template | Time | Space |
|----------|------|-------|
| **Fixed-Size** | O(n) | O(1) or O(k) |
| **Variable-Size** | O(n)* | Problem dependent |

*Each element added/removed at most once

## 🏋️ Practice Problems

1. **Maximum Sum Subarray of Size K**
2. **Minimum Window Substring**
3. **Longest Substring with At Most K Distinct Characters**
4. **Longest Substring Without Repeating Characters**
5. **Subarrays with K Different Integers**
6. **Permutation in String**
7. **Count Number of Nice Subarrays**

## 🎯 Quick Reference

### Fixed-Size Skeleton
```
FOR r FROM 0 TO length(array) - 1:
    add_element(array[r])
    IF r >= k THEN:
        remove_element(array[r - k])
    record_answer()
```

### Variable-Size Skeleton
```
l ← 0
FOR r FROM 0 TO length(array) - 1:
    add_element(array[r])
    WHILE violates_constraint():
        remove_element(array[l])
        l ← l + 1
    record_answer()
```

## 🚀 Problem-Solving Strategy

1. **Identify**: Is this about contiguous segments?
2. **Classify**: Fixed or variable window size?
3. **Design**: Choose template and define state
4. **Implement**: Add/remove operations and constraint checking
5. **Optimize**: Ensure answer updates happen at the right time

---

*Master the sliding window pattern to efficiently solve a wide range of array and string problems!*

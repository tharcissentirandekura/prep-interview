tests = [
    # Basic alternating already correct
    ([1, -1, 2, -2], [1, -1, 2, -2]),

    # All positives then negatives
    ([3, 1, 2, -1, -2, -3], [3, -1, 1, -2, 2, -3]),

    # Starting with negative (should reorder to start positive)
    ([-1, 1], [1, -1]),

    # Larger input with mixed order
    ([5, -3, 7, -1, 9, -4, 2, -6], [5, -3, 7, -1, 9, -4, 2, -6]),

    # Reversed input starting negative
    ([-2, -4, 1, 3, 5, 7], [1, -2, 3, -4, 5, -7]),  # Note: last negative changed for matching count

    # All positives or all negatives (invalid case but good to test behavior)
    ([1, 2, 3, 4], []),  # No negatives to interleave
    ([-1, -2, -3, -4], []),  # No positives to interleave

    # Equal positives and negatives but shuffled
    ([10, -1, 20, -2, 30, -3], [10, -1, 20, -2, 30, -3]),

    # Edge case: empty list
    ([], []),

    # Edge case: two elements, both positive (invalid)
    ([1, 2], []),

    # Edge case: two elements, both negative (invalid)
    ([-1, -2], []),

    # Longer alternating sequence starting with positive
    ([1, -1, 2, -2, 3, -3, 4, -4], [1, -1, 2, -2, 3, -3, 4, -4]),

    # Longer alternating sequence starting with negative (should reorder)
    ([-1, 1, -2, 2, -3, 3, -4, 4], [1, -1, 2, -2, 3, -3, 4, -4]),
]
def run_tests(function):
    for idx, (inp, expected) in enumerate(tests, 1):
        result = function(inp)
        print(f"Test {idx}: {'PASS' if result == expected else 'FAIL'}")
        if result != expected:
            print(f"  Input:    {inp}")
            print(f"  Expected: {expected}")
            print(f"  Got:      {result}")

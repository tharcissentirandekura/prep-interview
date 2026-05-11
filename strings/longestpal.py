def longestpalindrome(s):
    # check: expand around center
    # as longs left <= 0 and left == right and right >= end
    # we stop the expansion

    # for even string
    # we start with a gap between char:
    # right pointer will be 1 higher left
    # for odd: right = left = i
    # for even: left = i and right = i + 1
    # at each step:
    # left >= 0 and right < len(s) and s[left] == s[right]

        # we exapnd sinve we are in bounds

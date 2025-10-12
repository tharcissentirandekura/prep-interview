def findFirstMissingPositiveValue(input):
    # find min value >= 0
    # min_value = float('inf')
    # for num in input:
    #     if num >= 0 and num < min_value:
    #         min_value = num
    # # now find missing by checking values one by one
    # sequence = min_value
    # print("Sequence:",sequence)
    # if sequence > 1 and sequence - 1 not in input:
    #     return sequence - 1
    # else:
    #     while sequence in input:
    #         sequence += 1
    #     return sequence

    # BETTER WAY: O(n) time and O(n) space

    unique = set(input)

    # We can assume that we have 1-difference elements in list if nothing is missing
    for i in range(1, len(input) + 1):
        if i not in unique:
            return i #we don't have this number
    # if every element in the middle exists
    # so return the next value of the seequence
    return len(input) + 1 #last value
        



cases = [[4,3,-1,1],[1,2,0],[0, 1, 2],[0, 3, 4]]
for nums in cases:
    print(findFirstMissingPositiveValue(nums))
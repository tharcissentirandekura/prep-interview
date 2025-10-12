from collections import Counter
from collections import deque,defaultdict

# O(n) time, O(1) space
def findPositonIfSorted(nums, target):
    smaller = 0
    same = 0
    for num in nums:
        if num == target:
            same += 1
        elif num < target:
            smaller += 1
    return list(range(smaller, smaller + same))
# O(n) time, O(n) space
def findPositionMostFrequentElement(input):
    counts = Counter(input)
    most_frequent = counts.most_common(1)[0]
    return findPositonIfSorted(input,most_frequent[0])
    print(most_frequent)

# O(n) space O(nlogn) time
def mapElementToPosition(input):
    # This is O(n^2)
    # res = {}
    # for target in input:
    #     p = findPositonIfSorted(input,target)
    #     res[target] = p
    
    # array = [0] * len(input)

    # for i in range(len(input)):
    #     index = res[input[i]].pop(0)
    #     array[i] = index

    # BETTER WAY: O(nlogn)

    # Sort: O(nlogn) => merge sort
    ordered = sorted(input)
    # O(n) space => using hashmap
    ordered_map = defaultdict(list)
    # O(N) => looping in the ordered map with hosts all input values
    for pos,val in enumerate(ordered):
        ordered_map[val].append(pos)

    # now construct the res
    res = [] #new additional space
    # O(n)
    for orig_num in input:
        res.append(ordered_map[orig_num].pop(0))
    # total is O(2n)
    print(res) #O(2n) + O(nlogn)


nums = [33,44,33,11,22]

target = 22

print(findPositonIfSorted(nums,target))
print(findPositionMostFrequentElement(nums))
print(mapElementToPosition(nums))
#Max Consecutive Ones

"""
Given a binary array nums, return the maximum number of consecutive 1's in the array.

 
Example 1:

Input: nums = [1,1,0,1,1,1]
Output: 3
 
index ==0 --> 1
i == 1 --> 1
i == 2 --> 0
ignore the first two 1s

i == 3 --> 1
.
.
.
i < len(nums-1)
return the len(result)
result = []

l, r = 0,0 
if (nums[l])and nums[r] is not equal to 1:

Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.
Example 2:
                           
                           l          
Input: nums =   [1,1,1,0,1,1,1,1,1]  
Output: 2

"""
def findMaxConsecutiveOnes(nums):


    """ 
        Since we are moving forward no matter what condition
        and one pointer works fine
        we can use a for loop
    """

    for num in nums:
        if num == 1:
            local_count += 1
            max_count_ones = max(max_count_ones,local_count)
        else:
            local_count = 0
    return max_count_ones
def findMaxConsecutiveOnes2(nums):

    

    """
        local_count = 0 # no flipping included
        max_count = 2 # has flipping 
        flipped = True
        
        nums2 = [0,1,0,1,1,1,1]:
        what if nums3 = [0,1,0,1,0,0]
                         [0,1]; [1,0,1]; return 3

            [0,1] [1,0,1,1,1,1]
            [0,1,1,1,1]
        # variable sliding window
        #  the size of the window is not fixed but dynamic
        # if we alrafy have a zero, we move left
        # 2 pointers


    """


    l,r = 0,0
    max_window_count = 0
    zero_count = 0
    # nums2 = [1,0,1,0,1,1,0,1]:


    while r < len(nums):
        if nums[r] == 0:
            zero_count += 1
        # shrink from left until we have at most one zero
        while zero_count > 1:
            if nums[l] == 0:
                zero_count -= 1
            l += 1
        max_window_count = max(max_window_count,r - l + 1)
        # expand the window
        r += 1
    return max_window_count

    
test_cases = [
    ([1,1,1,1], 4),
    ([0,0,0,0], 1),
    ([1,0,1,1,0], 4),
    ([0,1,0,1,1,1,1], 6),  # corrected from 5 to 6
    ([1,1,0,1,1,0,1,1,1], 6),
    ([1,0,1,0,1], 3),
    ([0], 1),
    ([1], 1),
    ([1,1,1,0,1,1,1], 7),
    ([0,1,1,1,0,1,1,1,0], 7),  # corrected from 6 to 7
]

for i, (nums, expected) in enumerate(test_cases, start=1):
    result = findMaxConsecutiveOnes2(nums)
    print(f"Test case {i}: input={nums} → got {result}, expected {expected}")
    if result == expected:
        print("  ✅ Passed")
    else:
        print("  ❌ Failed")

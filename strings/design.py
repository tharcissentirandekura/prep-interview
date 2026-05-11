from typing import List


class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
    def sumRange(self, left: int, right: int) -> int:
        print(self.nums)
        n = (right - left + 1)
        prefix =[0] * n
        prefix[0] = self.nums[left]
        
        for i in range(1,n):
            prefix[i] = prefix[i - 1] + nums[left + 1]
            left += 1
        print(prefix)
nums = [-2, 0, 3, -5, 2, -1]
obj = NumArray(nums)
param_1 = obj.sumRange(0,3)
print(param_1)
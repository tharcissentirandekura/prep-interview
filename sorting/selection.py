def selectionSort(nums):
    for i in range(len(nums) - 1):
        # smallest element will be at i
        minIndex = i
        for j in range(i + 1, len(nums)):
            # we compare the new value with the current smallest value
            if nums[j] < nums[minIndex]:
                # update small<value index
                minIndex = j
        # swap
        nums[i], nums[minIndex] = nums[minIndex], nums[i]
    return nums


nums = [5, 2, 4,7, 6, 1, 3,7]
print(selectionSort(nums))
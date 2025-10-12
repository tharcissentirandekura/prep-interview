def insertionSort(nums):
    # We need to move from index = 1
    # compare
    # if we see a value smaller that the last values, we go from there coming back to see where to insert it

    # this can also be used for anything 
    # for example charactes
    for i in range(1,len(nums)):
        j = i - 1 # to start at 0
        while j >= 0 and nums[j + 1] < nums[j]:
            # swap
            temp = nums[j + 1]
            nums[j + 1] = nums[j]
            nums[j] = temp
            j -= 1
    return nums
# nums = [5, 2, 4, 6, 1, 3]
nums = ['z', 'a', 'm', 'b', 'x', 'c', 'p', 'k']
print(insertionSort(nums))
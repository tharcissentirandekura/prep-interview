def lengthOfLIS(nums):
    n = len(nums)

    memo = [1]* n
    # each is initialized to 1 because we can take that element

    # for each range windw
    for i in range(n):
        # for all over j that is valid up to i
        for j in range(i):
            if nums[j] < nums[i]:
                # this is valid j
                # take the max if we include the value
                memo[i] =  1 + max(memo[i], memo[j])
    print(memo)
    return max(memo)








nums = [[10,9,2,5,3,7,101,18],[0,1,0,3,2,3],[7,7,7,7,7,7,7]]

print(lengthOfLIS(nums[1]))
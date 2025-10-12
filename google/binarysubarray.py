def binarySubArrayWithSum(input, k):
    # use sliding window
    # dynamic window

    
    r,l = 0,0
    res = []

    while r < len(input) and l < len(input):
        count = sum(input[l:r + 1])
        if count > k:
            l += 1
        elif count == k:
            res.append(input[l:r + 1])
            l += 1
        else:
            r += 1
    
    return res

nums = [1,0,1,1,0]
print(binarySubArrayWithSum(nums,2))

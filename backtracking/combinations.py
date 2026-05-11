def getCombinations(n,k):

    res = []

    def generateComb(i,curr):
        # base case
        if len(curr) == k:
            res.append(curr.copy())
            return 
        
        # if i > n:
        #     return 
# \        # add the element
        # curr.append(nums[i])

        # generateComb(i + 1,nums,res,curr)
        # # backtrack
        # curr.pop()
        # # skip current element 
        # generateComb(i + 1,nums,res,curr)
        for j in range(i,n+1):
            curr.append(j)
            generateComb(j + 1,curr)
            # backtrack
            curr.pop()
    generateComb(1,[])
    return res

def combinationSum(candidates, target):

    res = []

    def generate(i,curr,total):
        if total == target:
            res.append(curr.copy())
            return 
        # if start 
        if i >= len(candidates) or total > target:
            return 
        
        curr.append(candidates[i])
        total += candidates[i]
        generate(i,curr,total) #keep adding teh number 
        # backtrack
        curr.pop()
        total -= candidates[i]
        # exlude the number
        generate(i + 1,curr,total)
    generate(0,[],0)
    return res

def permutations(nums):
    
    def generate(i):
        if i == len(nums):
            return [[]]
        res = []
        perms = generate(i + 1)
        for p in perms:
            for j in range(len(p) + 1):
                copyP = p.copy()
                copyP.insert(j,nums[i])
                res.append(copyP)
        return res
    
    return generate(0)
def minCostClimbingStairs(cost):
    n = len(cost)
    memo = [0] * (n + 1)
    for i in range(2,n + 1):
        memo[i] = min(cost[i - 1]  + memo[i - 1],cost[i - 2]  + memo[i - 2])
    return memo[n]
def rob(nums) -> int:
    n = len(nums)
    memo = [0] * (n + 1)
    memo[0] = nums[0]
    memo[1] = max(nums[0],nums[1])
    

    for i in range(2,n):
        memo[i] = max(nums[i] + memo[i - 2], memo[i - 1])
    return memo[n - 1]
nums = [1,1,3,3]
print(rob(nums))
from typing import List

# generate all subsets with from a list with duplicates
# we can make a substle change for the no duplicate to, we just have to avoid checking if the num in already in curr and if 
# currset was onlready in the res
def getUniquesSubsets(nums):
    res,currSet = [],[]
    nums.sort()
    generateSet(0,nums,currSet,res)
    return res

def generateSet(i,nums,currSet:List,res:List):
    if i >= len(nums):
        res.append(currSet.copy())
        return 
    # decide to include it
    currSet.append(nums[i])
    # include next number
    generateSet(i + 1, nums,currSet,res)
    # Decide not to include
    # remoing the one we added an dmove on
    currSet.pop()
    generateSet(i + 1,nums,currSet,res)
    return 


nums= [1,2,1]
print(getUniquesSubsets(nums))
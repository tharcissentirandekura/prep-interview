import heapq


def findKthElement(nums, k):
    heap = []
    if not nums:
        return 0
    
    for num in nums:
        heapq.heappush(heap,num)
        # we got k values, we can start taking out the smallest one since we only need the biggest k values
        print("Current heap:", heap)
        if len(heap) > k:
            print("Removed:",heapq.heappop(heap), "heap is:", heap)
            
    return len(heap) if heap else False
def findKthElementB(nums,k):
    '''
        - Use k fixed array
        - and remove and add some values as we progress
        - This will take O(k) space and O(n.k) time
        - a little worse that heap use for O(n) time but space the same
    '''
    # I guess we can assume that k is in range of nums
    if not nums or k < 1 or k > len(nums):
        return 0
    
    dq = []
    
    for num in nums:
        i = 0
        # go to the position to insert our new value
        print(dq)
        for value in dq:
            if num >= value:
                break
            i += 1
        # insert the value
        dq.insert(i,num)
        # if len(dq) > k:
        #     # we have extended the list
        #     dq.pop()
    return dq[-1]
        
    


nums = [3,2,1,5,6,4]

print(findKthElementB(nums, 2))



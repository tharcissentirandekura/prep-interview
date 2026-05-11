def minDifferenceLoads(loads):
    # we have N processes
    #  we have 2 servers
    # assign each process to of of the 2 servers
    #  we want abs if difference to be as small as possible


    # Partition problem

    '''
    parition problem
        split a set into two subsets with sums as equal as possibl

        Equivalent questions:
            - Find subset whose sum is as close as possile to half the total sum
        - This is a classic dp: similar to 0/1 napsack
    '''

    S = sum(loads)
    # pick a subset with sum x and the other subset automatically
    # will be S - x
    half = S // 2
    memo = [False] * (half + 1)
    memo[0] = True

    # process eacg load
    for load in loads:
        # update dp backwards
        for s in range(half,load -1 , -1):
            if memo[s - load] == True:
                memo[s] = True
    
    # find largest/best
    best = 0
    for s in range(half, -1,-1):
        if memo[s] == True:
            best = s
            break
    # computer min diff
    diff = S - 2*best
    return diff


A = [1,2,3,4,5]
print(minDifferenceLoads(A))
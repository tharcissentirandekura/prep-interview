def knapsack(c,bags):
    # init 
    n = len(bags)
    memo = [[0] * (c + 1) for _ in range(n + 1)]
    # print(memo)


    # base case
    # filling 
    # d is the weight
    for d in range(c):
        memo[0][d] = 0
    
    #  
    for j in range(1,n): #each bag
        for d in range(c): #each capac
            v,w = bags[j]
            # print(v,w)
            if w <= d:
                memo[j][d] = max(v + memo[j - 1][c - w], memo[j - 1][c])
            else:
                memo[j][d] = memo[j - 1][d]
    print(memo,len(memo))
    return memo[n-1][c-1]
bags = [(4,5),(4,2),(7,3),(1,1)]
print(knapsack(8,bags))
    
    

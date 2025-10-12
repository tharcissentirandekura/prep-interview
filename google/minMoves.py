def minMoves(input,A):
    moves = 0

    prev = 0 #prefix
    for i in range(len(A)):
        # print(input[r], A[r])
        if A[i] < prev:
            moves += prev - A[i]
        else:
            prev = A[i]
        
    print(moves)

input = [0, 0, 0, 0, 0]
A = [1, 0, 1, 2, 2, 0]
print(minMoves(input, A))
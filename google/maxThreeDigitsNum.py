def maxThreeDigits(digits):
    k = 3
    stack = []
    n = len(digits) 
    for i in range(n):
        d = digits[i]
        while stack and len(stack) + (n - i) > k and stack[-1] < d:
            stack.pop()
        if len(stack) < k:
            stack.append(d)
        # if digit is full

    
    num = 0
    for d in stack:
        num = num * 10 + d
    return num
print(maxThreeDigits([7, 2, 3, 3, 4, 9]))  # 749
print(maxThreeDigits([0, 0, 5, 7]))        
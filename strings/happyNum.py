def isHappy(n):
    seq = []
    sums = 0
    
    for digit in str(n):
        seq.append(n)
        if len(str(n)) == 1:
            sums = n * n
        else:
            sums += int(digit) * int(digit)
        n = sums
    print(seq)
print(isHappy(16))


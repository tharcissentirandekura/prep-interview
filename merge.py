def solution(s1, s2):

    freq_s1 = {char: 0 for char in s1}
    freq_s2 = {char: 0 for char in s2}
    for char in s1:
        freq_s1[char] += 1
    for char in s2:
        freq_s2[char] += 1

    # merge
    res = ""
    size = min(len(s1),len(s2)) - 1
    i,j = 0,0
    while i < size and j < size:
        # s2 is smaller
        if freq_s1[s1[i]] == freq_s2[s2[j]]:
            print("here",s1[i],s2[j])
            # usual
            if s1[i] == s2[j]:
              res += s1[i]
              i += 1
              j += 1
            elif s1[i] > s2[j]:
                res += s2[j]
                j += 1
            else:
                res += s1[i]
                i += 1
        elif freq_s1[s1[i]] > freq_s2[s2[j]]:
            # s2 is smaller
            res += s2[j]
        else:
            res += s1[i]
            i += 1
    res += s1[i:]
    res += s2[j:]
    print(s1,":",s2,":",res)
    print(freq_s1,":",freq_s2)
    return res


s1 = "uchlmfelno"
s2="gr"

print(solution(s1,s2))


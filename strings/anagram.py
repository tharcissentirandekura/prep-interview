def removeAnagrams(words):
        if len(words) == 0:
            return []
        def isanagram(s,t):
            countS = {}
            countT = {}
            if len(s) != len(t):
                return False
            for i in range(len(s)):
                countS[s[i]] = 1 + countS.get(s[i],0)
                countT[t[i]] = 1 + countT.get(t[i],0)
            return countS == countT

        size = len(words) - 1
        i = 1
        while i <= size:
            if isanagram(words[i - 1],words[i]):
                print(words[i-1],words[i])
                del words[i]
                size -= 1
                i = i - 1
            i += 1
        return words
words = ["abba","baba","bbaa","cd","cd"]
print(removeAnagrams(words))
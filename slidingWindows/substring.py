def lengthOfLongestSubstring(s):
    l, r = 0, 0
    # if len(string) == 0:
    #     return 0
    # if len(string) == 1:
    #     return 1
    # hashmap: counter 
    window_count:dict = {}
    window_var = ""
    longest = 0
    while r < len(s):
        
        # add right character to the hashmap and incrementing its frequency by 1 if exist
        if s[r] not in window_count:
            window_count[s[r]] = 1
        else:
            # if it was there, increment its count by 1
            window_count[s[r]] += 1
        # check if we need to shrink
        #we add s[r] :we 
        while window_count[s[r]] > 1:
            # s[r]: recently added character causes duplicates
            print("shrink:",window_count)
            # duplicates
            # remove it
            if s[l] == s[r]:
                print(s[l],s[r])
                window_count[s[r]] -= 1
            else:
            # move the pointer
                window_count[s[l]] -= 1
            l += 1
        # expand
        print(window_count)
        r += 1
        
s = "abacda"
print(lengthOfLongestSubstring(s))
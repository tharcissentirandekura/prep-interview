from collections import Counter

def characterReplacement(s: str, k: int):
        
    freq = Counter(s)
    # most frequent
    s1,s2 = freq.most_common()
    
    replacements = s1[1] - k
    print(f"Replace {s2[0]} with {s1[0]} {k} time and leave {replacements} {s2[0]}")

print(characterReplacement("AAABABB",2))
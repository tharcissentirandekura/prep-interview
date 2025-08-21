import sys
def reversing(s:str) -> str:
    right = len(s) - 1
    res = ""
    while right >= 0:
        res += s[right]
        right -= 1
    return res

# test
tests = [
    ('hello','olleh'),
    ('racecar','racecar'),
    ('man','nam'),
    ('',''),
    ('s','s')
]

for test,expected in tests:
    res = reversing(test)
    passed = 'PASSED' if res == expected else 'FAILED'
    print(f"TEST FOR {test} {passed}")


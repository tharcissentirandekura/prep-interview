def minNumberofRows(students):
    # base case
    if len(students) == 0:
        return 0
    if len(students) == 1:
        return 1
    
    # main code
    rows = []
    tails = []
    # add the first student
    rows.append([students[0]])
    tails.append(students[0])

    # go through all other students
   
    for i in range(1, len(students)):
        added = False

        j,r = 0,len(rows) - 1
        # index to add: initially bigger like not found
        index = len(tails)
        # find that index
        while j <= r:
            mid = (j + r) // 2
            if tails[mid] >= students[i]:
                index = mid
                r = mid - 1
            else:
                j = mid + 1
        # place student
        if index < len(tails):
            rows[index].append(students[i])
            tails[index] = students[i]
            added = True
        if not added:
            rows.append([students[i]])
            tails.append(students[i])

            
    return rows

students = [5,4,3,6,1]
print(minNumberofRows(students))


"""
Optimization:

Use binary search
"""


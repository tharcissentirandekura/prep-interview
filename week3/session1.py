
from collections import deque

def arrange_guest_arrival_order(arrival_pattern):
    result = []
    stack = []

    n = len(arrival_pattern)

    for i in range(n + 1):
        stack.append(str(i + 1))
        
        if i == n or arrival_pattern[i] == 'I':
            
            while stack:
                status = stack.pop()
                result.append(status)

    return ''.join(result)



def reveal_attendee_list_in_order(attendees):
    attendees.sort(reverse=True)
    queue = deque()
    for attendee in attendees:
        # if queue:
            # queue.appendleft(queue.pop())
        queue.rotate(1)
        queue.appendleft(attendee)
    return queue

    

def arrange_attendees_by_priority1(attendees, priority):
    stack = []
    temp = []
    res = []
    for num in attendees:
        if num < priority:
            res.append(num)
        elif num == priority:
            temp.append(num)
        else:
            stack.append(num)
    res.extend(temp)
    res.extend(stack)
    print(res)
            
def arrange_attendees_by_priority2(attendees, priority):
    low = mid = 0
    high = len(attendees) - 1

    while mid <= high:
        if attendees[mid] < priority:
            attendees[low],attendees[mid] = attendees[mid],attendees[low]
            low += 1
            mid += 1
        elif attendees[mid] > priority:
            attendees[mid],attendees[high] = attendees[high],attendees[mid]
            high -= 1
        else:
            mid += 1
    return attendees

# Not solved
def rearrange_guests(guests):
    n = len(guests)
    queue = deque()
    res = []
    alt = 'neg'
    for i in range(n):
        
        if guests[i] < 0 and alt == 'neg':
            if queue:
                c = queue.popleft()
                if c >= 0:
                    res.append(c)
                    alt = 'pos'
            if not queue and i == 0:
                queue.append(guests[i])
        if guests[i] < 0 and alt == 'pos':
            res.append(guests[i])
            alt = 'neg'

        if guests[i] >= 0 and alt == 'neg':
            res.append(guests[i])
            alt = 'pos'
        if guests[i] >= 0 and alt == 'pos':
            if queue:
                c =  queue.popleft()
                if c < 0:
                    res.append(c)
                    alt = 'neg'
            queue.append(guests[i])
    return res

def min_changes_to_make_balanced(schedule):
    stack = []
    unmatched_closing = 0
    for p in schedule:
        if p == "(":
            stack.append(p)
    
        elif stack:
            if p == ")":
                stack.pop()
            else:
                unmatched_closing += 1
        if not stack and p == ")":
            stack.append(p)
                
    return len(stack) + unmatched_closing

print(min_changes_to_make_balanced("())"))
print(min_changes_to_make_balanced("(((")) 
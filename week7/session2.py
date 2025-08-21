# Problem 1: Find Millenium Falcon Part

def check_stock(inventory, part_id):
    """
        input: inventory:
            - each element is an integer ID of a part you stock in your shop
        part_id: representing the integer ID of the part Han Solo is looking for

        return: True if found, False if not found
        [1, 2, 5, 12, 20]
        mid = 5
    """

    # mid = len(inventory) // 2
    left = 0
    right = len(inventory) - 1

    while left <= right:
        mid = (right + left) // 2
        # print(f"{left}, {mid}, {right}")
        if inventory[mid] == part_id:
            return True

        elif inventory[mid] > part_id:
            # print("update right")
            right = mid - 1

        elif inventory[mid] < part_id:
            # print("updating left")
            left = mid + 1

        # mid = (right - left) // 2

    return False

    
# Problem 2: Find Millenium Falcon Part II
def check_stock(inventory, part_id):
    
    l= 0
    r = len(inventory) - 1

    def check_helper(inventory, l, r, part_id):
        mid= (l+r) // 2
        if l>r:
            return False

        if inventory[mid] == part_id:
            return True

        elif inventory[mid] > part_id:
            r= mid - 1
            return check_helper(inventory, l, r, part_id)

        elif inventory[mid] < part_id:
            l = mid + 1
            # print("right ")
            return check_helper(inventory, l, r, part_id)

    # ch = check_helper(inventory, l, r, part_id)
    # print("inv:",ch)
    return check_helper(inventory, l, r, part_id)
    
# Problem 3: Find First and Last Frequency Positions
"""

Use two binary searches
    One for right part and find first
    One to find last
"""
def find_frequency_positions(transmissions, target_code):
    def find_first(transmissions, target_code):
        low, high = 0, len(transmissions) - 1
        first = -1
        while low <= high:
            mid = (low + high) // 2
            if transmissions[mid] == target_code:
                first = mid
                high = mid - 1  # Continue searching in the left half
            elif transmissions[mid] < target_code:
                low = mid + 1
            else:
                high = mid - 1
        return first

    def find_last(transmissions, target_code):
        low, high = 0, len(transmissions) - 1
        last = -1
        while low <= high:
            mid = (low + high) // 2
            if transmissions[mid] == target_code:
                last = mid
                low = mid + 1  # Continue searching in the right half
            elif transmissions[mid] < target_code:
                low = mid + 1
            else:
                high = mid - 1
        return last

    first = find_first(transmissions, target_code)
    last = find_last(transmissions, target_code)

    return (first, last)

# Problem 4: Smallest Letter Greater Than Target

def next_greatest_letter(letters, target):
    low = 0
    high = len(letters) - 1
    while low <= high:
        mid = (low + high) // 2        
        if letters[mid] > target:
            # so target is small
            high = mid - 1
        else:
            low = mid + 1
    # index = low % len(letters)
    return letters[low] if low < len(letters) else letters[0]
        
"""
Analysis:

Input: 
    letters = ['a', 'a', 'b', 'c', 'c', 'c', 'e', 'h', 'w'], target = 'd'
    Initial low = 0, high = 8.
    Compute mid = (0 + 8) // 2 = 4. letters[4] = 'c', which is less than 'd'. Update low = 5.
    Compute mid = (5 + 8) // 2 = 6. letters[6] = 'e', which is greater than 'd'. Update high = 5.
    Compute mid = (5 + 5) // 2 = 5. letters[5] = 'c', which is less than 'd'. Update low = 6.
    Exit loop (low = 6, high = 5). Return letters[low % len(letters)] = letters[6] = 'e'.

"""
letters = ['c', 'f', 'j']
print(next_greatest_letter(letters, 'c'))
# Problem 5: Find K Closest Planets
"""
Planet with distance a is closer to target_distance than planet with distance b if:

|a - target_distance| < |b - target_distance|
|a - target_distance| == |b - target_distance| and a < b


"""

def find_closest_planets(planets, target_distance, k):
    # find the closest planet
    low,high = 0, len(planets) - 1
    closest_index = -1
    while low <= high:
        mid = (low + mid) // 2
        if planets[mid] == target_distance:
            closest_index = mid
            break
        elif planets[mid] > target_distance:
            low = mid + 1
        elif planets[mid] < target_distance:
            high = mid + 1
    # find k closest planets
    left,right = closest_index - 1, closest_index + 1


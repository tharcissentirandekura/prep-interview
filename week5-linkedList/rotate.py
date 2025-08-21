from session2 import Node,print_linked_list

def rotate_list(head:Node):
    if not head:
        return head
    
    # point to middle
    slow = head  #this will be the middle
    fast = head

    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next
    # create the first list up to middle
    first = Node(head.value) #our new head
    curr = head.next
    new = first

    while curr != slow:
        new.next = Node(curr.value)
        new = new.next
        curr = curr.next
    
    # create a new one
    new_head = Node(first.value)
    curr = first.next
    new = new_head

    while first and slow:
        new.next = Node(slow.value)
        new = new.next
        curr = curr.next
    return new_head


    
    

head = Node(1, Node(2, Node(0, Node(3, Node(4, Node(5))))))
print("---------all lists ---------")
print_linked_list(head)
print("_______first part_________")
print_linked_list(rotate_list(head))

    




from session2 import Node

def traverse_circular_recursive(curr:Node,head:Node):
    # recursively
    if not head:
        return 
    print(curr.value, end=" -> ")

    if curr.next == head:
        print(head.value)
        return 
    traverse_circular_recursive(curr.next,head)
def traverse_circular_iterative(head:Node):

    if not head:
        return 
    curr = head

    while curr:
        print(curr.value,end=" -> ")
        curr = curr.next
        if curr == head:
            break
    print(head.value)

def is_circular(head:Node):
    # use fast and slow
    if not head:
        return False
    curr = head

    while curr:
        curr = curr.next
        if curr == head:
            return True
    return False

    """
        use fast and slow
        fast = head
        slow = head
        while fast and fast.next:
            if slow == fast:
                return True
            fast = fast.next.next
            slow = slow.next
        return False
    """
    
# create a circular LinkedList
tail = Node(5)
head = Node(1, Node(2, Node(0, Node(3, Node(4, tail)))))
tail.next = head #point the tail to head
# End of creation
head1 = Node(1, Node(2, Node(3, Node(3))))

traverse_circular_recursive(head,head)
traverse_circular_iterative(head1)
print("Yes" if is_circular(head) else "No")      
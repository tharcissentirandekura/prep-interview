class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# For testing
def print_linked_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "\n")
        current = current.next

def find_max(head):
    maxim = 0

    curr = head
    while curr:
        if curr.value > maxim:
            maxim = curr.value
        curr = curr.next
    return maxim

def remove_tail(head):
    if head is None:
        return None
    if head.next is None:
        return None 
        
    current = head
    while current.next.next: 
        current = current.next

    current.next = None 
    return head
def populate(head:Node,values):

    if len(values) == 0:
        return None
    head = Node(values[0])
    curr = head

    for i in range(1,len(values)):
        value = values[i]
        node = Node(value)
        curr.next = node
        curr = node
        
    return head


    
        



def delete_dupes(head):
    tempNode = Node("temp")
    curr = head
    while curr.next:
        # what if we use another while to check if the current.next has the same value
        if curr.value == curr.next.value:
            curr = curr.next
            tempNode = curr.next
        curr = curr.next
    print(curr.value) 
    return tempNode

# head = Node(1, Node(2, Node(3, Node(3, Node(4, Node(5))))))

# Linked List: 1 -> 2 -> 3 -> 3 ->3-> 4 -> 5
# print_linked_list(delete_dupes(head))
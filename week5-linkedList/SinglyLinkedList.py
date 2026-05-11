from typing import List


class ListNode:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.size = 0
    
class SinglyLinkedList:
    def add(self,item,head:ListNode):
        curr = head
        while curr.next:
            curr = curr.next
        curr.next = ListNode(item)
        return head
    def printNodes(self,head:ListNode):
        # first value is dummy node
        curr = head.next
        while curr:
            print(curr.value, end=" -> " if curr.next else "\n")
            curr = curr.next
    # removing the last node
    def remove(self,head:ListNode):
        pos = 0
        curr = head
        while curr.next:
            curr = curr.next
            pos += 1
        # now move the the nth - 1 element

        head2 = head
        count = 0
        while count < pos and head2:
            head2 = head2.next

        print(head2)
    def modifiedList(self,nums:List,head:ListNode):
        nums = set(nums)
        if not nums or not head:
            return head
        if head and head.val in nums:
            nums.remove(head.val)
            head = head.next
        curr = head
        while curr:
            if curr.val in nums:
                nums.remove(curr.val)
                

    def getUniqueValues(self,nums:List,head:ListNode):
        if not head:
            return []
        if head.value not in nums:
            nums.append(head.value)
            self.getUniqueValues(nums,head.next)
        return nums 

    
       
head = ListNode(None)
Linkedlist = SinglyLinkedList()
values = [4,5,6,7,2]
for num in values:
    Linkedlist.add(num,head)
Linkedlist.printNodes(head)
nums = Linkedlist.getUniqueValues([],head.next)
print(nums)
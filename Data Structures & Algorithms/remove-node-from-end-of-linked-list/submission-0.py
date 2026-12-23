# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        tmp = head
        length = 0
        
        while tmp:
            length += 1
            tmp = tmp.next
        
        removal_int = length - n

        if removal_int == 0:
            return head.next

        tmp = head

        for i in range(length - 1):
            if (i + 1) == removal_int:
                tmp.next = tmp.next.next
                break
            
            tmp = tmp.next
        
        return head
        
        

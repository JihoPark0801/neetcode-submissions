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
        
        tmp1 = head

        if removal_int == 0:
            return head.next

        count = 0
        while tmp1:
            if count + 1== removal_int:
                tmp1.next = tmp1.next.next
                break
            count += 1
            tmp1 = tmp1.next
        
        return head
        

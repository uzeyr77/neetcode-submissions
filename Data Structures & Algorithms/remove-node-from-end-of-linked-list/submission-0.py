# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # reverse the list
        # then have an index that starts at 1
        # go through the list until right before n
        # then have the node before the nth index point to the node after the nth index

        prev = None
        while head:
            nxt = head.next
            head.next = prev
            prev = head
            head = nxt
        
        # the list is reversed
        # head is at the last node 
        # 1 -> 2 -> 3-> 4 -> null n = 2
        # 4 -> 3 -> 2 -> 1 -> null
        # 
        index = 0
        tail = prev
        while tail:
            if (index + 1) == n:
                if tail.next.next:
                    tail.next = tail.next.next
                else:
                    tail.next = None
            tail = tail.next
            index += 1
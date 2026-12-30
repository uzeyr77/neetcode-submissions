# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # O(n) solution w/ O(1) space

        # find the middle, for even lists equal amount of nodes
        # for odd, the first half has + 1 node

        # eventually, slow.next is the head of the second list
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next # move by one
            fast = fast.next.next # move by two

        # reverse the second list
        # this allows us to get that n-1, n-2, n-3 elements

        # given: 1 -> 2 -> 3 -> 4 -> 5
        # we want to do none <- 4 <- 5
        second = slow.next # at 4
        prev = slow.next = None # basically doing 4 -> None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        # at the end of this loop, prev is the last element in the list
        # and the second half of the list is pointing in reverse
        # the pattern is: i, n - i, i+1, n - i
        # so the first half of the list is used to 
        # 'insert' the ones in order, and then the other is done by the second half

        first = head # first node
        second = prev # last node

        while second:
            tmp1, tmp2 = first.next, second.next # preserve the next elems
            first.next = second # basically i -> n-1
            second.next = tmp1 # basically i + 1 -> n-2
            first = tmp1 # move forward
            second = tmp2 # move backwards
        
        



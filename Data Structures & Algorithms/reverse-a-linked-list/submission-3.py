class Solution:
    def reverseList(self, head):
       # nxt
       # curr
       # prev
       # None <- 1 -> 2 -> 3
       # nxt = curr.next (2) (3)
       # curr.next = prev (None) (1)
       # prev = curr (1) (2)
       # curr = nxt (2) (3)

        nxt = None
        curr = head
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        head = curr
        return prev


        

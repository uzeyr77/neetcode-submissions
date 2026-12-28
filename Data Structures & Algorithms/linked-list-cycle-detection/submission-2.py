# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # logically, the element that is first visited twice
        # is the beginning of the cycle
        # use a hashmap to keep track of elements I have come across
        # if I reach a node n and it is already in the map then there is a cycle and return True immediately
        # return false otherwise
        m = []
        while head is not None: # continue until the end or until a visited node is reached
            if head in m:
                return True
            m.append(head) # does not matter what we store as the value
            head = head.next

        
        return False
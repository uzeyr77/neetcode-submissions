# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # logically, the element that is first visited twice
        # is the beginning of the cycle
        # use a hashmap to keep track of the index the node is at
        # (node, index) if we find that node in map
        # then that is the begninning of the cycle and we return that 
        # index
        m = {}
        while head is not None: # continue until the end or until a visited node is reached
            if head in m:
                return True
            m[head] = 1
            head = head.next

        
        return False
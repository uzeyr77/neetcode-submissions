# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # could traverse the entire list once to get the # of nodes
        # then traverse again until the node_count - curr_index = n - 1
        # that would be the node right before the target
        # have the node right before the target point to the next node after the target
        # then because no node is pointing to it it should be removed
        
        if n == 0:
            return head.next
        
        total_nodes = 0
        traversal_head = head
        while traversal_head:
            traversal_head = traversal_head.next
            total_nodes += 1 # n = 4


        traversal_head = head # start at the beginning again
        curr_index = 0
        while True:
            if (total_nodes - n - 1) < 0: # the first or only node needs to be removed
                head = head.next
                break
            elif curr_index == abs(total_nodes - n - 1): # check if we are right before the nth node (hence -1)
                if traversal_head:
                    traversal_head.next = traversal_head.next.next # have the current node point to the next.next       
                break
            traversal_head = traversal_head.next
            curr_index += 1
        return head

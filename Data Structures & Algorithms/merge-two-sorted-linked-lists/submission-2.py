# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return Optional[ListNode(0)]
        elif not list1:
            return list2
        elif not list2:
            return list1

        res = ListNode(0, None)
        
        # only move up, if that list.val is used
        # e.i 1 -> 2 -> 4 and 1 -> 3 -> 5
        # 1 == 1, add list1's 1 and move list1 up, keep list2 whrre it is
        # 1 < 3, so now list2.val is smaller so use that one and move list2 up 1
        # 2 < 3, so now list1.val is smaller so use that one and move list1 up 1
        #... so 
        # 1, 1, 2, 3, 

        # 1,2,3,
        # 1,2,4,5,2,7
        # 1,1,2,2,3,4,
        res_head = res
        while list1 and list2:
            if list1.val < list2.val:
                res.val = list1.val
                res.next = list1
                list1 = list1.next
            elif list2.val < list1.val:
                res.val = list2.val
                res.next = list2
                list2 = list2.next
            else: # when they both have the same val, move list1 up only
                res.val = list1.val
                res.next = list1
                list1 = list1.next
                #
            res = res.next
        
        if list1:
            res.val = list1.val
        elif list2:
            res.val = list2.val
    

        return res_head
                    




        
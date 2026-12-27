# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # if not list1 and not list2:
        #     return Optional[ListNode]
        # elif not list1:
        #     return list2
        # elif not list2:
        #     return list1

        res = ListNode()
        tail = res
        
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
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        
        if list1:
            tail.next = list1
        elif list2:
           tail.next = list2
    

        return res.next
                    




        
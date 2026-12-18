# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2
        p = None
        head = None
        if p1 and p2:
            if p1.val < p2.val:
                p = p1
                p1 = p1.next
            else:
                p = p2
                p2 = p2.next
            head = p
            while p1 and p2:
                if p1.val < p2.val:
                    p.next = p1
                    p = p.next
                    p1 = p1.next
                else:
                    p.next = p2
                    p = p.next
                    p2 = p2.next
            if p1:
                p.next = p1
            elif p2:
                p.next = p2
        elif p1:
            head = p1
        elif p2:
            head = p2        
        return head

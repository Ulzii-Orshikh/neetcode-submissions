# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        mySet = set()
        while head and head not in mySet: 
            mySet.add(head)
            head = head.next

        if head is None: 
            return False
        else: 
            return True

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        holder = head
        reverse = None

        while holder:
            nxt = holder.next
            holder.next = reverse
            reverse = holder
            holder = nxt

        return reverse

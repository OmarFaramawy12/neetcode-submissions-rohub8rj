# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, next = head)

        slow , fast = dummy , dummy
        # first Loop: make the fast pointer be ahead apart of the slow pointer by n
        for _ in range(n):
            fast = fast.next

        prev = dummy
        while fast:
            prev = slow
            slow = slow.next
            fast = fast.next
            
        prev.next = slow.next
        
        return dummy.next
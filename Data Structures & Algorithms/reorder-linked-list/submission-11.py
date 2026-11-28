# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Step-1: Split the linked list into two halves (finding the middle of linked list) 
        # aim: exiting step-1 with the slow pointer is the middle

        slow , fast = head , head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # pivot: middle of linked list
        pivot = slow.next
        slow.next = None

        # step-2: Reverse the order of the second half of linked list

        prev = None
        curr = pivot
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
       
    
        # step-3: merging the 2 halves together

        list1 = head
        list2 = prev        # prev: beginning of reversed list2 (second half)
        # case-1: two linked list contain elements (taking two linked list are equal in length)
        while list2:
           tmp1 , tmp2 = list1.next , list2.next
           list1.next = list2
           list2.next = tmp1
           list1 = tmp1
           list2 = tmp2



           
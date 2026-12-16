# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math 

class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head

        while curr and curr.next:
            tmp = curr.next 
            gcd = math.gcd(curr.val, curr.next.val)
            new_node = ListNode(gcd, tmp)
            curr.next = new_node
            curr = tmp 

        return head
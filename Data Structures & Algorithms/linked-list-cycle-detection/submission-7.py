# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        ht = set()

        while head:
            if head in ht:
                return True
            
            ht.add(head)
            head = head.next
        
        return False
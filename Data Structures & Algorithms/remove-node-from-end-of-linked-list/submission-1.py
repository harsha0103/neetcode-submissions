# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        new=head
        second=self.rev(head,None)
        
        prev=ListNode()
        prev.next=second
        new_sec=prev
        while n-1>0 and second:
        
            prev=prev.next
            second=second.next
            n-=1
        
        if prev and second:
            prev.next=second.next
        
        return self.rev(new_sec.next,None)


            
    

    def rev(self,head,prev):
        if not head:
            return prev
        n=head.next
        head.next=prev
        return self.rev(n,head)
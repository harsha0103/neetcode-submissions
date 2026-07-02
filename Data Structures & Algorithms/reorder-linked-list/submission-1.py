# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast=head
        half=head
        while fast and fast.next:
            half=half.next
            fast=fast.next.next
        prev=half.next
        half.next=None
        second=self.rev(prev,None)
        first=head
        while second:
            temp1,temp2=first.next,second.next
            first.next=second
            first=first.next
            first.next=temp1 
            first=first.next
            second=temp2

        
    
    def rev(self,half,prev):
        if not half:
            return prev
        new=half.next
        half.next=prev
        return self.rev(new,half)
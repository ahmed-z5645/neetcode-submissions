# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        '''
        STEP BY STEPPPP:

        # go through the list of lists
        # append to a list (value, Node)
        # heapify list
        # heappop, append to master list
        # heappush next from pop if not null
        # continue until size of heap == 1
        # then put the rest of that list to the end
        # ez
        '''

        
        minHeap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(minHeap, (node.val, i, node))

        dummy = curr = ListNode()
        while minHeap:
            _, i, node = heapq.heappop(minHeap)
            curr.next = node
            curr = node
            if node.next:
                heapq.heappush(minHeap, (node.next.val, i, node.next))
        return dummy.next






        
        
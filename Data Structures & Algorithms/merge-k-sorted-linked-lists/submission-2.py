# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # each list is sorted, so at each point we should be able to take the min of each the lists and add it
        # so, lets make a pq for the current tail end of the list
        # then, we'll merge, popping until the size of our heap
        # is only 1
        # and we can tag that to the end of whatever list we have going
        '''
        [1,2,4] -> None

        [1,3,5] -> None

        [3,6]
           ^
        result = [dummy, 1, 1, 2, 3, 3, 4, 5, 6 -> None]
        '''

        heap = [] # value, row, col, Node
        for i in range(len(lists)):
            curr = lists[i]
            if curr:
                heap.append((curr.val, i, 0, curr))

        heapq.heapify(heap)

        curr = ListNode(None)
        dummy = curr
        while heap:
            val, row, col, temp = heapq.heappop(heap)
            curr.next = temp
            curr = curr.next
            if temp.next:
                n = temp.next
                heapq.heappush(heap, (n.val, row, col + 1, n))

        return dummy.next


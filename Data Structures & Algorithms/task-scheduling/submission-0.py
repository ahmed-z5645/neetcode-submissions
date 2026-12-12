class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
        count
        create a maxheap (use -cnt)
        pop from maxheap
        append pop from maxheap into a queue with time for release
        check if the queue needs to release an item back into heap
        if no maxheap, then jump time to next queue release
        if no q and no maxheap, then finished!
        '''

        count = Counter(tasks)

        maxHeap = []

        for i in count.values():
            maxHeap.append(-i)
        
        heapq.heapify(maxHeap)

        time = 0
        q = deque()
        while maxHeap or q:
            time += 1

            if not maxHeap:
                time = q[0][1]
            else:
                left = 1 + heapq.heappop(maxHeap)
                if left != 0:
                    q.append([left, time + n])

            if q and q[0][1] == time:
                addBack = q.popleft()[0]
                heapq.heappush(maxHeap, addBack)


        return time



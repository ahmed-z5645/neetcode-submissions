class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
        count
        create a maxHeap
        
        iterate through maxHeap
        pop from maxHeap, and add to queue with time of release
        if no maxHeap, then jump to when q is done
        
        if q is done, and maxHeap is done, then done!
        '''

        count = Counter(tasks)

        maxHeap = [-c for c in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque()
        while maxHeap or q:
            time += 1

            # jump to time, so that we deque later
            if not maxHeap:
                time = q[0][1]
            else:    
                left = 1 + heapq.heappop(maxHeap)
                if left != 0:
                    q.append([left, time + n])

            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])

        return time



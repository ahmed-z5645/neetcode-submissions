class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # we should prioritize the most frequent tasks first!
        # build up a frequency table, and then a priority queue
        # then we can pop the most frequent, and put it in a timeout queue
        # keep going until there is no pq or q


        freq = defaultdict(int)
        for task in tasks:
            freq[task] += 1

        pq = [] #(frequency)
        for task, f in freq.items():
            pq.append(-f)
            # - because its a min heap
        heapq.heapify(pq)

        q = deque() #(timeToDeque, f)
        time = 0
        while pq or q:
            #finish this vv
            time += 1
            if not pq:
                time = q[0][0]
            
            else:
                curr = 1 + heapq.heappop(pq)
                if curr != 0:
                    q.append((time + n, curr))

            if q and q[0][0] == time:
                new = q.popleft()
                heapq.heappush(pq, new[1])
        
        return time
                



        
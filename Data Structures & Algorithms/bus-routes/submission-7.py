class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        '''
        intuition: we must travel using as few buses as possible

        back to clustering lol!

        cluster via route

        then create a reachability graph for the clusters. run bfs on that graph. bang bang ez peasy
        '''

        if source == target:
            return 0

        # make clusters
        clusters = []
        for route in routes:
            s = set()
            for stop in route:
                s.add(stop)
            clusters.append(s)

        # we should have a stop -> cluster

        stopGraph = {}
        for route in routes:
            for stop in route:
                if stop not in stopGraph:
                    s = set()
                    for c in clusters:
                        if stop in c:
                            s.add(tuple(c))
                    
                    stopGraph[stop] = s

        if target not in stopGraph:
            return -1
            
        graph = defaultdict(set) #cluster -> cluster

        for i in clusters:
            for stop in i:
                for j in clusters:
                    if i != j and stop in j:
                        graph[tuple(i)].add(tuple(j))
                        graph[tuple(j)].add(tuple(i))

        # that way, we can find the start clusters
        # and then we'll do a end clusters

        start = []
        end = []

        for c in clusters:
            if source in c:
                if target in c:
                    return 1
                start.append(c)
            if target in c:
                end.append(c)
        
        # and we can look cluster search bfs minimum.
        
        # iterate through each start cluster
        # check if target in current node
        # if so? store minimum; move on
        # store a seen set (no need to count moves)
        
        # add all connecting clusters from this cluster that haven't been visited to the queue

        minimum = -1
        for s1 in start:
            seen = set()

            q = deque() # (cluster, transfers)
            q.append((s1, 1))

            while q:
                currC, transfers = q.popleft()

                seen.add(tuple(currC))

                if currC in stopGraph[target]:
                    if minimum == -1:
                        minimum = transfers
                    else:
                        minimum = min(minimum, transfers)
                else:
                    for c in graph[tuple(currC)]:
                        if c not in seen:
                            q.append((c, transfers + 1))

        return minimum


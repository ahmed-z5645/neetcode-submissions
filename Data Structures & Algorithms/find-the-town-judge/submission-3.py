class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        '''
        outdegree = 0
        in degree = n - 1

        indegree - outdegree = n - 1
        n - 1 - 0 = n - 1

        A -> B
             ^
             |
             C
        '''

        graph = defaultdict(int)

        for rel in trust:
            graph[rel[0]] -= 1
            graph[rel[1]] += 1

        for person, degree in graph.items():
            if degree == n - 1:
                return person

        return -1 

        


       
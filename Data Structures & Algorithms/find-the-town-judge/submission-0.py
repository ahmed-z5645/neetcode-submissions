class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if len(trust) == 0:
            return -1
        if len(trust) == 1:
            return trust[0][1]

        # the judge has in degree of n - 1, and out degree of 0
        # this means the in - out must be 0
        # set up a table for each person, and calc indegree

        deg = defaultdict(int)

        for rel in trust:
            deg[rel[0]] -= 1
            deg[rel[1]] += 1

        for key, value in deg.items():
            if value == n - 1:
                return key

        return -1


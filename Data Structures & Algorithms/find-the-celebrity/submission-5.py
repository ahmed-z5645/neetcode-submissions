# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        can = 0
        for i in range(1, n):
            if i == can:
                pass
            elif knows(can, i):
                can = i

        for i in range(n):
            if i == can:
                pass
            elif knows(can, i) or not knows(i, can):
                return -1

        return can
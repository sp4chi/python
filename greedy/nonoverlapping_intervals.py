class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        if len(intervals) == 1:
            return 0

        intervals.sort(key=lambda x: x[1])

        ans = []

        prev = float("-inf")

        for s, e in intervals:
            if s >= prev:
                prev = e
                ans.append((s, e))
        return len(intervals) - len(ans)

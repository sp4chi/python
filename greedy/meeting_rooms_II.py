"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 1:
            return 1

        intervals.sort(key=lambda x: x.start)

        min_heap = []

        for i in intervals:
            if min_heap and i.start >= min_heap[0]:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, i.end)

        return len(min_heap)

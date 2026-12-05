# Last updated: 5/12/2026, 11:22:12 am
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])

        NI = [intervals[0]]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= NI[-1][1]:
                NI[-1][1] = max(NI[-1][1], intervals[i][1])
            else:
                NI.append(intervals[i])

        return NI

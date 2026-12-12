
from typing import List


class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sortedIntervals = sorted(intervals, key=lambda interval: interval.start)

        for i in range(1, len(sortedIntervals)):
            previous = sortedIntervals[i - 1]
            current = sortedIntervals[i]

            if current.start < previous.end:
                return False

        return True


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([], True),
        ([Interval(5, 10)], True),
        ([Interval(5, 10), Interval(10, 15)], True),
        ([Interval(5, 10), Interval(9, 15)], False),
        ([Interval(15, 20), Interval(5, 10), Interval(10, 15)], True),
    ]

    for intervals, expected in test_cases:
        actual = solution.canAttendMeetings(intervals)
        assert actual == expected, f"Expected {expected}, got {actual}"

    print("All tests passed")


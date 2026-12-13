from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        intervals.sort(key=lambda interval: interval[1])

        removals = 0
        previous_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < previous_end:
                removals += 1
            else:
                previous_end = end

        return removals


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
        ([[1, 2], [1, 2], [1, 2]], 2),
        ([[1, 2], [2, 3]], 0),
        ([], 0),
    ]

    for intervals, expected in test_cases:
        original = [interval[:] for interval in intervals]
        actual = solution.eraseOverlapIntervals(intervals)
        assert actual == expected, f"Input {original}: expected {expected}, got {actual}"

    print("All tests passed")

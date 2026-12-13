from typing import List


class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if not points:
            return 0

        points.sort(key=lambda point: point[1])

        arrows = 1
        arrow_position = points[0][1]

        for start, end in points[1:]:
            if start > arrow_position:
                arrows += 1
                arrow_position = end

        return arrows

        
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([[10, 16], [2, 8], [1, 6], [7, 12]], 2),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], 4),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], 2),
        ([[-2147483646, 2147483646]], 1),
        ([], 0),
    ]

    for points, expected in test_cases:
        actual = solution.findMinArrowShots(points[:])
        assert actual == expected, f"Expected {expected}, got {actual}"

    print("All tests passed")

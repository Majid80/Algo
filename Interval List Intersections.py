from typing import List


class Solution:
    def intervalIntersection(
        self,
        firstList: List[List[int]],
        secondList: List[List[int]],
    ) -> List[List[int]]:
        result = []
        first_index = 0
        second_index = 0

        while first_index < len(firstList) and second_index < len(secondList):
            first_start, first_end = firstList[first_index]
            second_start, second_end = secondList[second_index]

            start = max(first_start, second_start)
            end = min(first_end, second_end)

            if start <= end:
                result.append([start, end])

            if first_end < second_end:
                first_index += 1
            else:
                second_index += 1

        return result


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (
            [[0, 2], [5, 10], [13, 23], [24, 25]],
            [[1, 5], [8, 12], [15, 24], [25, 26]],
            [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]],
        ),
        ([[1, 3], [5, 9]], [[2, 5], [7, 10]], [[2, 3], [5, 5], [7, 9]]),
        ([], [[1, 10]], []),
    ]

    for first, second, expected in test_cases:
        actual = solution.intervalIntersection(first, second)
        assert actual == expected, f"Expected {expected}, got {actual}"

    print("All tests passed")

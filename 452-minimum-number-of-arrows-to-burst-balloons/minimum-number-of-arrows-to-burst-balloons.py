
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:

        # Sort balloons by ending position
        points.sort(key=lambda x: x[1])

        arrows = 0
        end = float('-inf')

        for start, finish in points:

            # If current balloon is not covered
            if start > end:
                arrows += 1
                end = finish

        return arrows

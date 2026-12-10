
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        # Store each number and its index
        pos = {num: i for i, num in enumerate(nums)}

        # Apply all operations
        for old, new in operations:
            index = pos[old]

            nums[index] = new

            del pos[old]
            pos[new] = index

        return nums

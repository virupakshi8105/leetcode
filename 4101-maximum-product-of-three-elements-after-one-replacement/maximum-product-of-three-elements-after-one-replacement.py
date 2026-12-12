
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        # Maximum positive product using replacement
        ans = max(
            10**5 * nums[n-1] * nums[n-2],
            -10**5 * nums[0] * nums[n-1],
            10**5 * nums[0] * nums[1]
        )

        # Maximum product without replacement
        ans = max(ans, nums[0] * nums[1] * nums[n-1])
        ans = max(ans, nums[n-3] * nums[n-2] * nums[n-1])

        return ans

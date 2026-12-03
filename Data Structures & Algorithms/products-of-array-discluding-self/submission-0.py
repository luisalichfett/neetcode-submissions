from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not isinstance(nums, list) or not 2 <= len(nums) < 10**5:
            return []

        if any(not isinstance(num, int) or not -30 <= num < 30 for num in nums):
            return []

        n = len(nums)
        res = [1] * n

        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res


if __name__ == "__main__":
    solution = Solution()

    print(solution.productExceptSelf([1, 2, 4, 6]))
    print(solution.productExceptSelf([-1, 0, 1, 2, 3]))

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not isinstance(nums, List) or len(nums) < 2 or len(nums) > 10**3:
            return []

        if not isinstance(target, int) or target < -(10**7) or target > 10**7:
            return []

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] < -(10**7) or nums[i] > 10**7:
                    return []
                if nums[i] + nums[j] == target:
                    return [i, j]


if __name__ == "__main__":
    solution = Solution()

    print(solution.twoSum([3, 4, 5, 6], 7))
    print(solution.twoSum([4, 5, 6], 10))
    print(solution.twoSum([5, 5], 10))

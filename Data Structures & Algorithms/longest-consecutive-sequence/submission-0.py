class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not isinstance(nums, list) or not 0 <= len(nums) <= 10**5:
            return 0

        if any(not -(10**9) <= n <= 10**9 for n in nums):
            return 0

        unique_nums = set(nums)

        count = 1
        best = 0
        for num in unique_nums:
            if num - 1 not in unique_nums:
                count = 1
                while num + count in unique_nums:
                    count += 1
                best = max(best, count)

        return best


if __name__ == "__main__":
    solution = Solution()

    print(solution.longestConsecutive([2, 20, 4, 10, 3, 4, 5]))
    print(solution.longestConsecutive([0, 3, 2, 5, 4, 6, 1, 1]))

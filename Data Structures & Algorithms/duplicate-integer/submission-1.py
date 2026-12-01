from typing import List


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not isinstance(nums, List) or len(nums) <= 0 or len(nums) > 10**5:
            return False
        numsAreNotUnique = False
        unique_nums: list = []
        for num in nums:
            if num < -(10**9) or num > 10**9:
                return False
            if num not in unique_nums:
                unique_nums.append(num)
            else:
                numsAreNotUnique = True

        return numsAreNotUnique


if __name__ == "__main__":
    solution = Solution()

    input_example_1 = [1, 2, 3, 3]
    output_example_1 = solution.hasDuplicate(input_example_1)

    input_example_2 = [1, 2, 3, 4]
    output_example_2 = solution.hasDuplicate(input_example_2)

    print(
        f"Exemplo 1:\nInput: nums = {input_example_1}"
        f"\n\nOutput: {output_example_1}"
        f"\n\nExemplo 2:\nInput: nums = {input_example_2}"
        f"\n\nOutput: {output_example_2}"
    )

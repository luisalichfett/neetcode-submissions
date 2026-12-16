class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        if not isinstance(numbers, list) or not 2 <= len(numbers) <= 3 * (10**4):
            return []

        if any(
            not isinstance(num, int) or not -(10**3) <= num <= 10**3 for num in numbers
        ):
            return []

        if not isinstance(target, int) or not -(10**3) <= target <= 10**3:
            return []

        i, j = 0, len(numbers) - 1
        while i < j:
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]
            elif numbers[i] + numbers[j] < target:
                i += 1
            else:
                j -= 1


if __name__ == "__main__":
    solution = Solution()

    print(solution.twoSum([1, 2, 3, 4], 3))

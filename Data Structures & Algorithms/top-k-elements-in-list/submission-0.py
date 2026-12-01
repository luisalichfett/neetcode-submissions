from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not isinstance(nums, List) or not 1 <= len(nums) <= 10**4:
            return []

        if any(not -(10**3) <= n <= 10**3 for n in nums):
            return []

        counts = Counter(nums)

        if not isinstance(k, int) or k < 1 or k > len(list(counts)):
            return []

        return [element for element, _ in counts.most_common(k)]


if __name__ == "__main__":
    solution = Solution()

    print(solution.topKFrequent(nums=[1, 2, 2, 3, 3, 3], k=2))
    print(solution.topKFrequent(nums=[7, 7], k=1))

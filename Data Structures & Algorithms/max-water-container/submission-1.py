class Solution:
    def maxArea(self, heights: list[int]) -> int:
        if not isinstance(heights, list) or not 2 <= len(heights) <= 10**5:
            return 0

        if any(not isinstance(h, int) or not 0 <= h <= 10**4 for h in heights):
            return 0

        i, j, max_area = 0, len(heights) - 1, 0
        while i < j:
            height = min(heights[i], heights[j])
            area = height * (j - i)

            if area > max_area:
                max_area = area
            else:
                if height == heights[i]:
                    i += 1
                else:
                    j -= 1

        return max_area


if __name__ == "__main__":
    solution = Solution()

    print(solution.maxArea([1, 7, 2, 5, 4, 7, 3, 6]))
    print(solution.maxArea([2, 2, 2]))
    print(solution.maxArea([1, 7, 2, 5, 12, 3, 500, 500, 7, 8, 4, 7, 3, 6]))

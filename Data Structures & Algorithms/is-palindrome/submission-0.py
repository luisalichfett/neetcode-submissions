import re


class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not isinstance(s, str) or not 1 <= len(s) <= 10**3:
            return False

        cleaned = re.sub(r"[^A-Za-z0-9]", "", s).lower()

        return cleaned == cleaned[::-1]


if __name__ == "__main__":
    solution = Solution()

    print(solution.isPalindrome("Was it a car or a cat I saw?"))
    print(solution.isPalindrome("tab a cat"))
    print(solution.isPalindrome("   "))

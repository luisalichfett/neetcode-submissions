from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not isinstance(strs, List) or len(strs) < 1 or len(strs) > 10**4:
            return []

        if any(not isinstance(s, str) or len(s) < 0 or len(s) > 100 for s in strs):
            return []

        grouped_anagrams = {}
        for s in strs:
            key = "".join(sorted(s))

            if key not in grouped_anagrams:
                grouped_anagrams[key] = []

            grouped_anagrams[key].append(s)

        return list(grouped_anagrams.values())


if __name__ == "__main__":
    solution = Solution()

    print(solution.groupAnagrams(["act", "pots", "tops", "cat", "stop", "hat"]))
    print(solution.groupAnagrams(["x"]))
    print(solution.groupAnagrams([""]))

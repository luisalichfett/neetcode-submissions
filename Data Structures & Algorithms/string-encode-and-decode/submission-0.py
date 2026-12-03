from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        if not isinstance(strs, list) or not 0 <= len(strs) < 100:
            return

        if any(not isinstance(s, str) or not 0 <= len(s) < 200 for s in strs):
            return

        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        while i < len(s):
            j = s.index("#", i)
            n = int(s[i:j])
            res.append(s[j + 1 : j + 1 + n])
            i = j + 1 + n
        return res


if __name__ == "__main__":
    strs = ["Hello", "World"]

    solution = Solution()

    encoded_string = solution.encode(strs)
    print(encoded_string)

    print(solution.decode(encoded_string))

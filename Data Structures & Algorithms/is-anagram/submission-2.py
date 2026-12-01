import unicodedata


class Solution:
    def strip_accents(self, s):
        lower_s = s.lower()
        return "".join(
            c
            for c in unicodedata.normalize("NFD", lower_s)
            if unicodedata.category(c) != "Mn"
        ).casefold()

    def isAnagram(self, s: str, t: str) -> bool:
        print(len(t))
        if not isinstance(s, str) or len(s) <= 0:
            return False
        elif not isinstance(t, str) or len(t) > 5 * (10**4):
            return False

        sorted_s = "".join(sorted(s, key=self.strip_accents))

        sorted_t = "".join(sorted(t, key=self.strip_accents))

        if sorted_s == sorted_t:
            return True
        else:
            return False


if __name__ == "__main__":
    solution = Solution()

    s_example_1 = "racecar"
    t_example_1 = "carrace"
    output_example_1 = solution.isAnagram(s_example_1, t_example_1)

    s_example_2 = "jar"
    t_example_2 = "jam"
    output_example_2 = solution.isAnagram(s_example_2, t_example_2)

    s_example_3 = "X"
    t_example_3 = "x"
    output_example_3 = solution.isAnagram(s_example_3, t_example_3)

    print(
        f'Exemplo 1:\nInput: s = "{s_example_1}", t = "{t_example_1}"'
        f"\n\nOutput: {output_example_1}"
        f'\n\nExemplo 2:\nInput: s = "{s_example_2}", t = "{t_example_2}"'
        f"\n\nOutput: {output_example_2}"
        f'\n\nExemplo 3:\nInput: s = "{s_example_3}", t = "{t_example_3}"'
        f"\n\nOutput: {output_example_3}"
    )

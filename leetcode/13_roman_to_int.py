class Solution:
    """
    https://leetcode.com/problems/roman-to-integer/
    """
    def __init__(self):
        self.roman_to_int_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

    def roman_to_int(self, s: str) -> int:
        length = len(s)
        result = 0
        for i in range(length - 1):
            if self.roman_to_int_map[s[i]] < self.roman_to_int_map[s[i + 1]]:
                result -= self.roman_to_int_map[s[i]]
            else:
                result += self.roman_to_int_map[s[i]]

        result += self.roman_to_int_map[s[length - 1]]
        return result


if __name__ == '__main__':
    sol = Solution()

    print(sol.roman_to_int('I'))
    print(sol.roman_to_int('III'))
    print(sol.roman_to_int('LVIII'))
    print(sol.roman_to_int('MCMXCIV'))

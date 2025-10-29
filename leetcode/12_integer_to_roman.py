class Solution:
    """
    https://leetcode.com/problems/integer-to-roman/
    """
    def __init__(self):
        self.int_to_roman_map = {
            1: 'I',
            5: 'V',
            10: 'X',
            50: 'L',
            100: 'C',
            500: 'D',
            1000: 'M'
        }

    def int_to_roman(self, num: int) -> str:
        result = []

        order = 0
        while num > 0:
            num, mod = divmod(num, 10)
            if mod == 4:
                result.append(self.int_to_roman_map[10 ** order * 5])
                result.append(self.int_to_roman_map[10 ** order])
            elif mod == 9:
                result.append(self.int_to_roman_map[10 ** (order + 1)])
                result.append(self.int_to_roman_map[10 ** order])
            elif mod < 4:
                for _ in range(mod):
                    result.append(self.int_to_roman_map[10 ** order])
            elif mod > 4:
                for _ in range(mod - 5):
                    result.append(self.int_to_roman_map[10 ** order])
                result.append(self.int_to_roman_map[10 ** order * 5])
            order += 1

        result.reverse()
        return "".join(dig for dig in result)


if __name__ == '__main__':
    sol = Solution()

    print(sol.int_to_roman(1))
    print(sol.int_to_roman(3))
    print(sol.int_to_roman(4))
    print(sol.int_to_roman(9))
    print(sol.int_to_roman(10))
    print(sol.int_to_roman(58))
    print(sol.int_to_roman(100))
    print(sol.int_to_roman(1994))
    print(sol.int_to_roman(1995))
    print(sol.int_to_roman(2025))

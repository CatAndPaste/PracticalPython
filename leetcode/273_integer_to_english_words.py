class Solution:
    """
    https://leetcode.com/problems/integer-to-english-words/
    """

    def __init__(self):
        self.int_to_word_map = {1: "One",
                                2: "Two",
                                3: "Three",
                                4: "Four",
                                5: "Five",
                                6: "Six",
                                7: "Seven",
                                8: "Eight",
                                9: "Nine",
                                10: "Ten",
                                11: "Eleven",
                                12: "Twelve",
                                13: "Thirteen",
                                14: "Fourteen",
                                15: "Fifteen",
                                16: "Sixteen",
                                17: "Seventeen",
                                18: "Eighteen",
                                19: "Nineteen",
                                20: "Twenty",
                                30: "Thirty",
                                40: "Forty",
                                50: "Fifty",
                                60: "Sixty",
                                70: "Seventy",
                                80: "Eighty",
                                90: "Ninety",
                                100: "Hundred",
                                }

        # in thousands (1000s)
        # 2^31 limit, so no trillions etc.
        self.order_to_word_map = {
            1: "Thousand",
            2: "Million",
            3: "Billion"
        }

    def thousand_to_words(self, num: int) -> str:
        res = []
        order = 0
        if 10 < num % 100 < 20:
            res.append(self.int_to_word_map[num % 100])
            order = 2
            num //= 100
        while num > 0:
            num, mod = divmod(num, 10)
            if mod != 0:
                if order < 2:
                    res.append(self.int_to_word_map[10 ** order * mod])
                else:
                    res.append(self.int_to_word_map[100])
                    res.append(self.int_to_word_map[mod])
            order += 1
        res.reverse()
        return " ".join(res)

    def number_to_words(self, num: int) -> str:
        if num == 0:
            return "Zero"
        res = []
        order_thousands = 0
        while num > 0:
            num, mod = divmod(num, 1000)
            if mod != 0:
                if order_thousands > 0:
                    res.append(self.order_to_word_map[order_thousands])
                res.append(self.thousand_to_words(mod))
            order_thousands += 1

        res.reverse()
        return " ".join(res)


if __name__ == '__main__':
    sol = Solution()

    print(sol.number_to_words(0))
    print(sol.number_to_words(1))
    print(sol.number_to_words(9))
    print(sol.number_to_words(10))
    print(sol.number_to_words(12))
    print(sol.number_to_words(58))
    print(sol.number_to_words(100))
    print(sol.number_to_words(1995))
    print(sol.number_to_words(2025))
    print(sol.number_to_words(12345))
    print(sol.number_to_words(1003025))
    print(sol.number_to_words(1000000))
    print(sol.number_to_words(2000340000))
    print(sol.number_to_words(1234567891))

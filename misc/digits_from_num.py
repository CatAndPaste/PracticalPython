def extract_digit(n, k):
    if (n % 10 ** (k - 1)) == n:
        return
    print(n // (10 ** (k - 1)) % 10)


extract_digit(56241531256137, 1)
extract_digit(565315317, 2)
extract_digit(5653125317, 3)
extract_digit(56317, 4)
extract_digit(6732, 5)

# https://leetcode.com/problems/palindrome-number/

def is_palindrome_1st(x: int) -> bool:
    """
    Первая итерация
    """
    if x < 0:
        return False

    if x == 0:
        return True

    orig_x = x
    rev = 0
    while x > 0:
        rev *= 10
        rev += x % 10
        x = x // 10

    return rev == orig_x


def is_palindrome_2nd(x: int) -> bool:
    """
    Вторая итерация
    Достаточно половины числа (для нечётных, убираем последнюю цифру из перевёрнутой части)
    """
    if x < 0 or (x != 0 and x % 10 == 0):
        return False

    rev = 0
    while x > rev:
        rev = rev * 10 + (x % 10)
        x = x // 10

    return x == rev or x == rev // 10


def is_palindrome_final(x: int) -> bool:
    """
    Финальная итерация
    Вторая итерация, но с divmod вместо % и //
    """
    if x < 0 or (x != 0 and x % 10 == 0):
        return False

    rev = 0
    while x > rev:
        x, digit = divmod(x, 10)
        rev = rev * 10 + digit

    return x == rev or x == rev // 10

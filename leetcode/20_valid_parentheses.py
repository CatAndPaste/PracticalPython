# https://leetcode.com/problems/valid-parentheses/description/

def is_valid_1st(s: str) -> bool:
    progress = []
    for sym in s:
        if sym in '([{':
            progress.append(sym)
        elif sym == ')':
            if not progress or progress[-1] != '(':
                return False
            else:
                progress.pop()
        elif sym == ']':
            if not progress or progress[-1] != '[':
                return False
            else:
                progress.pop()
        elif sym == '}':
            if not progress or progress[-1] != '{':
                return False
            else:
                progress.pop()

    return not progress


def is_valid(s: str) -> bool:
    """
    Код чище
    """
    progress = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for sym in s:
        if sym in '([{':
            progress.append(sym)
        else:
            if not progress or progress[-1] != pairs[sym]:
                return False
            else:
                progress.pop()

    return not progress


print(is_valid("([])"))
print(is_valid("([)]"))
from typing import List, Dict

# https://leetcode.com/problems/longest-common-prefix/

def longest_common_prefix_1st(strs: List[str]) -> str:
    answer = ""
    for let in zip(*strs):
        if len(set(let)) == 1:
            answer += let[0]
        else:
            break
    return answer


def longest_common_prefix(strs: List[str]) -> str:
    """
    - считаем индекс, не пересобираем строку каждый раз
    - чище структура
    """
    i = 0
    for let in zip(*strs):
        if len(set(let)) != 1:
            break
        i += 1
    return "".join(strs[0][:i])


print(longest_common_prefix(["flower", "flow", "flight"]))
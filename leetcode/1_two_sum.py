from typing import List

# https://leetcode.com/problems/two-sum/


def two_sum(nums: List[int], target: int) -> List[int]:
    visited = {}
    for ix, num in enumerate(nums):
        diff = target - num
        if diff in visited:
            return [visited[diff], ix]
        if num not in visited:
            visited[num] = ix


if __name__ == '__main__':
    arr1 = [2, 7, 11, 15]
    target1 = 9
    res1 = two_sum(arr1, 9)

    arr2 = [3, 2, 4]
    target2 = 6
    res2 = two_sum(arr2, 6)

    arr3 = [3, 3]
    target3 = 6
    res3 = two_sum(arr3, 6)

    print(f"{res1} (target: {target1}) -> {[arr1[ix] for ix in res1]}")
    print(f"{res2} (target: {target2}) -> {[arr2[ix] for ix in res2]}")
    print(f"{res3} (target: {target3}) -> {[arr3[ix] for ix in res3]}")

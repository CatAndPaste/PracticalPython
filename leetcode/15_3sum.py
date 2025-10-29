from typing import List


class Solution:
    """
    https://leetcode.com/problems/3sum/
    """
    def three_sum_old(self, nums: List[int]) -> List[List[int]]:
        """
        Based on 1_two_sum solution
        """
        result = set()

        # укорачиваем список
        counter = {}
        nums_short = []   # не более 3-х повторяющихся элементов
        for i in nums:
            if i in counter:
                if counter[i] < 3:
                    counter[i] += 1
                    nums_short.append(i)
                else:
                    continue
            else:
                counter[i] = 1
                nums_short.append(i)

        # для каждого элемента i решаем задачу two_sum, где target = nums_short[i]
        for i, i_v in enumerate(nums_short):
            visited = {}
            target = i_v * -1
            for j, j_v in enumerate(nums_short):
                if i == j:
                    continue
                if (target - j_v) in visited.keys():
                    if i != j != visited[target - j_v]:
                        lst = [i_v, target - j_v, j_v]
                        lst.sort()
                        result.add(tuple(lst))
                else:
                    visited[j_v] = j

        return list(list(inner_lst) for inner_lst in result)

    def three_sum(self, nums: List[int]) -> List[List[int]]:
        """
        Based on 1_two_sum solution
        Cleaner and less OPs
        """
        # убираем дубликаты > 3 и сортируем
        result = []
        counts = {}
        nums_short = []
        for num in nums:
            if num in counts:
                if counts[num] < 3:
                    counts[num] += 1
                else:
                    continue
            else:
                counts[num] = 1
            nums_short.append(num)

        nums_short.sort()

        # обходим получившийся "упрощенный" список
        length = len(nums_short)
        for i in range(length):
            if nums_short[i] > 0:                               # только отрицательные и 0
                break
            if i > 0 and nums_short[i] == nums_short[i - 1]:    # не повторяем процесс для одного и того же значения
                continue
            target = nums_short[i] * -1
            visited = set()                                     # потенциальные кандидаты
            used = set()                                        # использованные j, чтобы избежать дубликатов :/
            for j in range(i + 1, length):                      # для i и меньше мы уже рассмотрели варианты
                needed = target - nums_short[j]
                if needed in visited and nums_short[j] not in used:
                    result.append([nums_short[i], target - nums_short[j], nums_short[j]])
                    used.add(nums_short[j])
                else:
                    visited.add(nums_short[j])

        return result


if __name__ == '__main__':
    sol = Solution()

    print(sol.three_sum([-1, 0, 1, 2, -1, -4]))
    print(sol.three_sum([-1, 0, 1]))
    print(sol.three_sum([-1, 0]))
    print(sol.three_sum([0, 0, 0]))
    print(sol.three_sum([2,-3,0,-2,-5,-5,-4,1,2,-2,2,0,2,-4,5,5,-10]))

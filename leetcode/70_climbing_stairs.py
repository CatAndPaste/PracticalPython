class Solution:
    """
    https://leetcode.com/problems/climbing-stairs/
    """

    def climb_stairs_old(self, n: int) -> int:
        """
        First attempt,
        gives TLE on big numbers
        """
        count = 0
        if n > 1:
            count += self.climb_stairs(n - 2)
        if n > 0:
            count += self.climb_stairs(n - 1)
        if n == 0:
            count += 1
        return count

    # cache:
    ways = {}

    def climb_stairs(self, n: int, cur: int = 0) -> int:
        if cur == n:
            return 1
        if cur > n:
            return 0

        if cur in self.ways:
            return self.ways[cur]

        count = 0
        count += self.climb_stairs(n, cur + 1)
        count += self.climb_stairs(n, cur + 2)

        self.ways[cur] = count

        return count


if __name__ == '__main__':
    sol = Solution()
    print(sol.climb_stairs(3))

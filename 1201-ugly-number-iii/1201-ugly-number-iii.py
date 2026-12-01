class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab = math.lcm(a, b)
        lac = math.lcm(a, c)
        lbc = math.lcm(b, c)
        labc = math.lcm(lab, c)
        def countUgly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // lab
                - x // lac
                - x // lbc
                + x // labc
            )
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if countUgly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
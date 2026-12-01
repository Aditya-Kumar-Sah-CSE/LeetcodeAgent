import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Helper to compute LCM safely using GCD
        def lcm(x: int, y: int) -> int:
            return x // math.gcd(x, y) * y

        # Precompute pairwise and triple LCMs for inclusion-exclusion
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        # Count how many numbers <= x are divisible by a, b, or c
        def count(x: int) -> int:
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc
                    + x // abc)

        # Binary search for the smallest x such that count(x) >= n
        lo, hi = 1, 2 * 10**9  # result is guaranteed to be within [1, 2e9]
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo

from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        # helper: lcm of two numbers
        def lcm(x, y):
            return x * y // gcd(x, y)

        # Step 2: how many numbers from 1 to x are divisible by a, b or c
        def count(x):
            return (x // a + x // b + x // c
                    - x // lcm(a, b)
                    - x // lcm(b, c)
                    - x // lcm(a, c)
                    + x // lcm(a, lcm(b, c)))

        # Step
        low = 1
        high = 2 * 10**9

        while low < high:
            mid = (low + high) // 2
            if count(mid) >= n:
                high = mid        # answer is mid or smaller
            else:
                low = mid + 1     # answer is bigger than mid

        return low
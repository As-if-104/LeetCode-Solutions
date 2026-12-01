class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return (x * y) // gcd(x, y)
        
        def count(x):
            return (x // a + x // b + x // c
                    - x // lcm(a, b) - x // lcm(b, c) - x // lcm(a, c)
                    + x // lcm(lcm(a, b), c))
        
        low, high = 1, 2 * 10**9

        while low < high:
            mid = (low + high) // 2
            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1
        
        return low
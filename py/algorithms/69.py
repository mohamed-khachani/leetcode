class Solution:
    def mySqrt(self, x: int) -> int:
        y: int = 1
        res: int = 0

        while res <= x:
            res = y * y
            y += 1

        return y - 2

print(Solution().mySqrt(4))
print(Solution().mySqrt(8))
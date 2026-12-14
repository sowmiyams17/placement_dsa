#MEDIUM SUM

class Solution:
    def smallestFactorization(self, num: int) -> int:
        if num < 10:
            return num

        digits = []

        for i in range(9, 1, -1):
            while num % i == 0:
                digits.append(i)
                num //= i

        if num != 1:
            return 0

        result = 0

        for d in reversed(digits):
            result = result * 10 + d

            if result > 2**31 - 1:
                return 0

        return result

#. Divide 2 numbers using Binary Search
class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        if dividend == 0:
            return 0
        if divisor == 0:
            return float('inf')
        
        negative = (dividend < 0) ^ (divisor < 0)
        dividend, divisor = abs(dividend), abs(divisor)
        
        left, right = 0, dividend
        while left <= right:
            mid = left + (right - left) // 2
            if mid * divisor == dividend:
                return -mid if negative else mid
            elif mid * divisor < dividend:
                left = mid + 1
            else:
                right = mid - 1
        
        return -right if negative else right    
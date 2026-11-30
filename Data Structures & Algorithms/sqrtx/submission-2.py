class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x
        midpoint = (low + high) // 2
        best = 0
        while low <= high:
            if midpoint ** 2 == x:
                return midpoint
            elif midpoint ** 2 < x:
                best = midpoint
                low = midpoint + 1
                midpoint = (low + high) // 2
            elif midpoint ** 2 > x:
                high = midpoint - 1
                midpoint = (low + high) // 2
        
        return best
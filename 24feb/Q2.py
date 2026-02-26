#find the min of an array
class Solution(object):
    def findMin(self, numsc):
        """
        :type nums: List[int]
        :rtype: int
        """
        low=0
        high=len(numsc)-1
        while low<high:
            mid=(low+high)//2
            if numsc[mid]>numsc[high]:
                low=mid+1
            else:
                high=mid
        return numsc[low]
        
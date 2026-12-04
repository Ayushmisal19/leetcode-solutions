class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = 0
        r = len(nums)-1
        p1 = -1
        p2 = -1

        while l<=r:
            m = (l+r)//2
            if nums[m] == target:
                p1 = m
                r = m -1
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        i = 0
        j = len(nums)-1
        while i<=j:
            m=(i+j)//2
            if nums[m]==target:
                p2=m
                i=m+1
            elif nums[m]<target:
                i=m+1
            else:
                j=m-1
        return [p1,p2]

            

        
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
      nums = sorted(set(nums))
      nums = list(nums)
      res = float('inf')
      if len(nums) > 2 :
        count = 0
        for i in nums[::-1]:
            if count <= 2:
                res = min(i,res)
                count +=1
            else:
                continue
        return res
      else:
        return nums[-1]


      
        
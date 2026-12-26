class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prod = 1
        countz = 0
        for num1 in nums:
            if num1 == 0:
                countz += 1
            else:
                prod *= num1
        
        if countz > 1:
            return [0] * len(nums)
        
        res = [0] * len(nums)
        for i , c in enumerate(nums):
            if countz:
                res[i] = 0 if c else prod
            else:
                res[i] = prod // c
        return res



        
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums)==0:return False
        se=set(nums)
        return False if len(se)==len(nums) else True  
        
        


        
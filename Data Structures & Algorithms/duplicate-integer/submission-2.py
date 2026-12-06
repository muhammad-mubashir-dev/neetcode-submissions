class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums)==0:return False
        nums.sort()
        prev=nums[0]
        for i in range(1,len(nums),1):
            if(nums[i]==prev):
                return True
            prev=nums[i]
        return False


        
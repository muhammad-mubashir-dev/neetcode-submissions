class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        l=0
        r=0
        for i in range(len(nums)):
            diff=target-nums[i]
            if diff in dic:
                l=i;
                r=dic[diff]
                break
            else:
                dic[nums[i]]=i
        return [min(l,r),max(l,r)]
            
class Solution:
    def trap(self, height: List[int]) -> int:
        if(len(height)==1 or len(height)==2):return 0
        l=0
        prefix=height[0]
        res=0
        n=len(height)
        r=n-1
        postfix=height[n-1]
        while l<r:
            if prefix<postfix:
                l+=1
                prefix=max(prefix,height[l])
                res+=prefix-height[l]
                
            else:
                r-=1
                postfix=max(postfix,height[r])
                res+=postfix-height[r]
        return res




            
        return res


       
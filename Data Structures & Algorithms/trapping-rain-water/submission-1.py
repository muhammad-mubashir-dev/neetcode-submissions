class Solution:
    def trap(self, height: List[int]) -> int:
        if(len(height)==1 or len(height)==2):return 0
    
        res=0
        n=len(height)
        prefix=[0]*n
        postfix=[0]*n
        prefix[0]=height[0]
        postfix[n-1]=height[n-1]

        for i in range(1,n):
            prefix[i]=max(height[i],prefix[i-1])
        for i in range(n-2,-1,-1):
            postfix[i]=max(height[i],postfix[i+1])
        for i in range(n):
            res+=min(postfix[i],prefix[i])-height[i]
        return res


        
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count=defaultdict(int)
        frq=0
        res=0
        st=0
        for i in range(len(s)):
            count[s[i]]+=1
            frq=max(frq,count[s[i]])
            while(i-st+1)-frq>k:
                count[s[st]]-=1
                st+=1
            res=max(res,i-st+1)
        return res
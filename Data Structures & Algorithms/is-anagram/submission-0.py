class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==0 and len(t)==0:return True
        if len(s)==0 or len(t)==0:return False
        s="".join(sorted(s))
        t="".join(sorted(t))
        if(s==t):
            return True 
        return False
        
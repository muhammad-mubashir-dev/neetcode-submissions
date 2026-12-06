class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==0 and len(t)==0:return True
        if (len(s)==0 or len(t)==0) or (len(s)!=len(t)):return False
        dic={}
        for i,j in zip(s,t):
            dic[i]=dic.get(i,0)+1
            dic[j]=dic.get(j,0)-1
        for val in dic.values():
            if(val!=0):return False
            
        return True


        
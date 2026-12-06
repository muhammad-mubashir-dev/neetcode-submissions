class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic=defaultdict(list)
        for s in strs:
            key=[0]*26
            for ch in s:
                key[ord(ch)-ord('a')]+=1
            dic[tuple(key)].append(s);
        return list(dic.values())
           

        
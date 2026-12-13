from collections import defaultdict


class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count = defaultdict(int)
        for c in s1:
            count[c] += 1

        l = 0
        r = len(s1) - 1

        while r < len(s2):
            temp = defaultdict(int)
            for i in range(l, r + 1):
                temp[s2[i]] += 1

            flag = True
            for k, v in count.items():
                if temp[k] != v:
                    flag = False
                    break

            if flag:
                return True

            l += 1
            r += 1

        return False
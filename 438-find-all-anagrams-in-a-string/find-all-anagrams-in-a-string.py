from collections import Counter
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        size = len(p)
        if size>len(s):  #handling the edgecase
            return []
        need = Counter(p)
        have = Counter(s[:size])
        answer = []
        if have==need:
            answer.append(0)
        for right in range(size,len(s)):
                have[s[right]]+=1
                leaving = s[right-size]
                have[leaving]-=1
                if have[leaving]==0:
                    del have[leaving]
                if have==need:
                    answer.append(right-size+1)
        return answer        
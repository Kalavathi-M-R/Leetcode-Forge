class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        count = 0
        for i in range(k):
            if s[i] in vowels:
                count += 1
        best = count
        for right in range(k,len(s)):
            if s[right] in vowels:
                count += 1
            if s[right-k] in vowels:
                    count-=1
            best = max(best,count)
        return best
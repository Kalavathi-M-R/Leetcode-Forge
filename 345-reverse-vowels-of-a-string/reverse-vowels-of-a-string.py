class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = []
        res = ""
        for char in s:
            if char.lower() in "aeiou":
                vowels.append(char)
        count = len(vowels)
        for char in s:
            if char.lower() in "aeiou":
                res += vowels[count-1]
                count-=1
            else:
                res += char
        return res
            
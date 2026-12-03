class Solution:
    def reverseWords(self, s: str) -> str:
        reverse_s = ""
        words = s.split()
        space = len(words)-1
        for word in words[::-1]:
            reverse_s += word
            if space!=0:
                reverse_s += " "
                space-=1
        return reverse_s

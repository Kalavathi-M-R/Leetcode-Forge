class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        char = list(s)
        left=0
        right=len(s)-1
        while left<right:
            if char[left].isalpha() and char[right].isalpha():
                char[left],char[right]=char[right],char[left]
                left+=1
                right-=1
            elif not char[left].isalpha():
                left += 1
            elif not char[right].isalpha():
                right -= 1
        return  "".join(char)
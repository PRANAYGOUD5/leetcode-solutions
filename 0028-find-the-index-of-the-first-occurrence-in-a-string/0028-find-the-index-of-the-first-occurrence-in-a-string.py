class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)-len(needle)+1):
            c=0
            for j in range(len(needle)):
                if haystack[i+j]==needle[j]:
                    c+=1
                else:
                    break
            if c==len(needle):
                return i
        return -1
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d={}
        for i in range(len(chars)):
            d[chars[i]]=limits[i]
        c=0
        for i in range(len(word)):
            if word[i] in d:
                if d[word[i]]>0:
                    c+=1
                    d[word[i]]-=1
        return c
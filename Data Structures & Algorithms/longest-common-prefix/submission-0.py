class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        word = min(strs,key=len)
        for i in range(len(word)):
            for x  in strs:
                if x[i] != word[i]:
                    return word[:i]
        return word


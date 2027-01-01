class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_seen, t_seen = dict(), dict()
        for x in s:
            s_seen[x] = s_seen.get(x,0) + 1
        for x in t:
            t_seen[x] = t_seen.get(x,0) + 1
        return s_seen == t_seen
        
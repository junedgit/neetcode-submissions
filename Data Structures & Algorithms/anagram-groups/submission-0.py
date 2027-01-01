class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = dict()

        for x in strs:
            x_sorted = "".join(sorted(x))
            if x_sorted in seen:
                box = seen[x_sorted]
                box.append(x)
            else:
                seen[x_sorted] = [x]
        return list(seen.values())

        
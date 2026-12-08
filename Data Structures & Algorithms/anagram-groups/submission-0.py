from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        base = 101

        for s in strs:
            key = 0

            for c in s:
                index=ord(c) - ord("a")
                key += base ** index

            groups[key].append(s)

        return list(groups.values())        
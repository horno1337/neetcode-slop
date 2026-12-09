class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1 = sorted(s1)
        substringset = set()


        for subs in range(len(s2)):

            substringset.add(''.join(sorted(s2[subs:subs+len(s1)])))

        if ''.join(s1) in substringset:
            return True
        return False
    
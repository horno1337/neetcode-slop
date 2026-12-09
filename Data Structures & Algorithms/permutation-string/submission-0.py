class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1 = sorted(s1)

        for subs in range(len(s2)):
            
            tmp = sorted(s2[subs:subs+len(s1)])
            

            if tmp == s1:
                return True

        return False
    
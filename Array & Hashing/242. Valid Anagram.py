class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        set1 = set(s)
        set2 = set(t)
        set3 = set1.difference(set2)
        status = False

        if len(set1) == len(set2) and len(set3) == 0 and len(s) == len(t):
            for i in set1:
                print(f"i : {i}, s.count(i) : {s.count(i)}, t.count(i) : {t.count(i)}")
                if s.count(i) != t.count(i):
                    status = False
                    break
                else:
                    status = True
                    
        if len(set1) == len(set2) == 0:
            status = True

        return status
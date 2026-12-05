class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        if n2 < n1: return False

        need = [0] * 26

        for c in s1:
            need[ord(c) - ord('a')] += 1
        
        has = [0] * 26

        for i in range(n1):
            has[ord(s2[i]) - ord('a')] += 1
        
        if need == has: return True
        
        for i in range(n1, n2):
            has[ord(s2[i]) - ord('a')] += 1
            has[ord(s2[i - n1]) - ord('a')] -= 1
            if need == has: return True
        
        return False
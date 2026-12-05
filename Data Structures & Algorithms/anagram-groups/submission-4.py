class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = defaultdict(list)

        for s in strs:
            hash = [0] * 26
            for i in range(len(s)):
                hash[ord(s[i]) - ord('a')] += 1
            hm[str(hash)].append(s)
        
        return list(hm.values())
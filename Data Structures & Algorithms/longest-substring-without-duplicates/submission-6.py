class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hm = defaultdict(int)
        ans = 0
        l = 0

        for r in range(len(s)):
            hm[s[r]] += 1
            while hm[s[r]] > 1:
                hm[s[l]] -= 1
                l += 1
            ans = max(ans, r - l + 1)
        return ans
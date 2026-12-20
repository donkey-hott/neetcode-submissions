class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = defaultdict(int)
        mostFrequent = 0
        ans = 0
        l = 0

        for r,char in enumerate(s):
            hm[char] += 1
            mostFrequent = max(mostFrequent, hm[char])
            if (r - l + 1) - mostFrequent > k:
                hm[s[l]] -= 1
                l += 1
            ans = max(ans, r - l + 1)
        return ans

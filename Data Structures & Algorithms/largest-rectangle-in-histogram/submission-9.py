class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        n = len(heights)
        ans = 0

        for i in range(n):
            startIdx = i
            while st and st[-1][1] > heights[i]:
                idx, h = st.pop()
                ans = max(ans, h * (i - idx))
                startIdx = idx
            st.append((startIdx, heights[i]))
        
        for idx, h in st:
            ans = max(ans, (n - idx) * h)
        
        return ans

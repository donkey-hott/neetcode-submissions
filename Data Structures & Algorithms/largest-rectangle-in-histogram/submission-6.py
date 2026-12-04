class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        n = len(heights)
        ans = 0

        for i in range(n):
            startIdx = i
            while st and heights[i] < st[-1][1]:
                idx, h = st.pop()
                ans = max(ans, (i - idx) * h)
                startIdx = idx
            st.append((startIdx, heights[i]))

        for i, h in st:
            ans = max(ans, (n - i) * h)
        
        return ans
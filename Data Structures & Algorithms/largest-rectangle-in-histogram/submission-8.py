class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        ans = 0
        n = len(heights)

        for i, val in enumerate(heights):
            startIdx = i
            while st and st[-1][1] > val:
                pastI, pastV = st.pop()
                ans = max(ans, (i - pastI) * pastV)
                startIdx = pastI
            st.append((startIdx, val))
        
        for idx, height in st:
            ans = max(ans, height * (n - idx))
        return ans

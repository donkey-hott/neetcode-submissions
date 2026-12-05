class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = None
        frequency = 0

        for n in nums:
            if frequency == 0: candidate = n
            if n == candidate: frequency += 1
            else: frequency -= 1
        return candidate

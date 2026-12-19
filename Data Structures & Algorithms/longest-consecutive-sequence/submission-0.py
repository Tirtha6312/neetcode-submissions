class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        maxlen = 0
        for num in nums:
            if num - 1 not in hs:
                leng = 1
                while num + leng in hs:
                    leng += 1
                maxlen = max(leng,maxlen)
        return maxlen

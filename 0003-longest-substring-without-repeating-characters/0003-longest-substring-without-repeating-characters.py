class Solution:
    def lengthOfLongestSubstring(self, s):
        d = {}
        left = 0
        ans = 0

        for right, ch in enumerate(s):
            if ch in d and d[ch] >= left:
                left = d[ch] + 1

            d[ch] = right
            ans = max(ans, right-left+1)

        return ans
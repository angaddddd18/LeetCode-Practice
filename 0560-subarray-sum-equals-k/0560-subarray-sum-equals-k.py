class Solution:
    def subarraySum(self, nums, k):
        d = {0: 1}
        prefix = 0
        count = 0

        for x in nums:
            prefix += x
            count += d.get(prefix-k, 0)
            d[prefix] = d.get(prefix, 0) + 1

        return count
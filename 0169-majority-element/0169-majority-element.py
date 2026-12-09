class Solution:
    def majorityElement(self, nums):
        count = 0
        candidate = None

        for x in nums:
            if count == 0:
                candidate = x
            if x == candidate:
                count += 1
            else:
                count -= 1

        return candidate
        
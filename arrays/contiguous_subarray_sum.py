class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        seen = {0: -1}
        summ = 0

        for i in range(len(nums)):
            summ += nums[i]
            remainder = summ % k
            if remainder in seen and i - seen[remainder] >= 2:
                return True
            elif remainder not in seen:
                seen[remainder] = i
        return False

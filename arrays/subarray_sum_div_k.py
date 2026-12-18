class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        cnt = 0
        seen = {0: 1}
        summ = 0
        for i in range(len(nums)):
            summ += nums[i]
            remainder = summ % k
            if remainder in seen:
                cnt += seen.get(remainder)
            seen[remainder] = seen.get(remainder, 0) + 1

        return cnt

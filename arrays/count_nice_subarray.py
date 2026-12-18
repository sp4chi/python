class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        cnt = 0
        seen = {0: 1}
        summ = 0
        for i in range(len(nums)):
            summ += nums[i] % 2

            if (summ - k) in seen:
                cnt += seen.get(summ - k)

            seen[summ] = seen.get(summ, 0) + 1
        return cnt

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        cnt = 0
        summ = 0
        seen = {0: 1}
        for i in range(len(nums)):
            summ += nums[i]

            if summ - k in seen:
                cnt += seen.get(summ - k)

            seen[summ] = seen.get(summ, 0) + 1

        return cnt

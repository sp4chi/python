class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        maxx = 0
        summ = 0
        seen = {0: -1}
        for i in range(len(nums)):
            if nums[i]:
                summ += nums[i]
            else:
                summ -= 1

            if summ in seen:
                maxx = max(maxx, i - seen[summ])
            else:
                seen[summ] = i
            print(seen)
        return maxx

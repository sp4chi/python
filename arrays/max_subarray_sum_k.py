class Solution:
    def longestSubarray(self, arr, k):

        maxx = 0
        summ = 0
        seen = {0: -1}
        for i in range(0, len(arr)):
            summ += arr[i]

            if summ - k in seen:
                window = i - seen[summ - k]
                maxx = max(maxx, window)
            if summ not in seen:
                seen[summ] = i

        return maxx

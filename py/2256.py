class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        i = 0
        suma_previa = 0
        suma_posterior = 0
        index_lower = 0
        lower = float("inf")

        while i < len(nums):
            if i == 0:
                suma_posterior = sum(nums)

            post = len(nums) - i - 1

            suma_previa += nums[i]
            suma_posterior -= nums[i]

            avg = abs(
                suma_previa // (i + 1) - ((suma_posterior // post) if post > 0 else 0)
            )

            prev_lower = lower
            lower = min(lower, avg)
            if prev_lower != lower:
                index_lower = i

            i += 1

        return index_lower


print(Solution().minimumAverageDifference([0]))

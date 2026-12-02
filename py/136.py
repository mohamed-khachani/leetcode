class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        arr = sorted(nums)
        i = 0
        l = len(nums) - 1
        while i < l:
            if arr[i] == arr[i+1]:
                i += 2
            else:
                return arr[i]

        return arr[-1]

print(Solution().singleNumber([2,2,1]))
print(Solution().singleNumber([4,1,2,1,2]))
print(Solution().singleNumber([1])) # :) :)
        
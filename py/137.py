class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        arr = sorted(nums)
        i = 0
        l = len(nums) - 2
        while i < l:
            if arr[i] == arr[i+1] == arr[i+2]:
                i += 3
            else:
                return arr[i]

        return arr[-1]

print(Solution().singleNumber([2,2,3,2]))
print(Solution().singleNumber([0,1,0,1,0,1,99]))
print(Solution().singleNumber([0,1,0,1,0,99,1])) # :) :)
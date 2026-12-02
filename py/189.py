class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        arr = []
        l = len(nums)
        for i in range(0, len(nums)):
            arr.append(nums[((i - k) % l)])
        nums[:] = arr

nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
print(Solution().rotate(nums, k))

nums = [-1, -100, 3, 99]
k = 2
print(Solution().rotate(nums, k))
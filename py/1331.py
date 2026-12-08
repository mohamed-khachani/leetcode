class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        ranks = {num: i + 1 for i, num in enumerate(sorted(set(arr)))}

        return [ranks[num] for num in arr]


arr = [0]
print(Solution().arrayRankTransform(arr))

print(Solution().arrayRankTransform([40, 10, 20, 30]))

print(Solution().arrayRankTransform([100, 100, 100]))

print(Solution().arrayRankTransform([37, 12, 28, 9, 100, 56, 80, 5, 12]))

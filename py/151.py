class Solution:
    def reverseWords(self, s: str) -> str:
        res = ""
        arr = s.strip().split(" ")
        for i in range(len(arr)-1,-1,-1):
            if len(arr[i]) != 0:
                res += arr[i]
                if i > 0:
                    res += " "
        return res

s = "the sky is blue"
print(Solution().reverseWords(s))

s = "  hello world  "
print(Solution().reverseWords(s))

s = "a good   example"
print(Solution().reverseWords(s)) # :) :)
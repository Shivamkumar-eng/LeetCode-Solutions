class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sumMax():
            stack = []
            total = 0

            for i in range(n + 1):

                while stack and (
                    i == n or nums[stack[-1]] < nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        def sumMin():
            stack = []
            total = 0

            for i in range(n + 1):

                while stack and (
                    i == n or nums[stack[-1]] > nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        return sumMax() - sumMin()
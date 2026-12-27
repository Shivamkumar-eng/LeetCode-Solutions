class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        current = []
        used = [False] * len(nums)

        def backtrack():
            if len(current) == len(nums):
                if current not in result:
                    result.append(current.copy())
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                current.append(nums[i])
                used[i] = True

                backtrack()

                current.pop()
                used[i] = False

        backtrack()
        return result
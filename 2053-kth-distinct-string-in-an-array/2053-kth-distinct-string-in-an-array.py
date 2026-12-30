class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic = {}

        for i in arr:
            dic[i] = dic.get(i, 0) + 1

        for i in arr:
            if dic[i] == 1:
                k -= 1

                if k == 0:
                    return i

        return ""
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic={}
        count=0
        ans=[]
        for i in arr:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        for j in dic:
            if dic[j]==1:
                count+=1
                ans.append(j)
        if count<k:
            return ""
        else:
            return ans[k-1]
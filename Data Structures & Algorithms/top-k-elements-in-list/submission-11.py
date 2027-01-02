from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=defaultdict(int)
        mx=0
        for i in nums:
            d[i]+=1
            mx=max(d[i],mx)
        
        res_d=defaultdict(int)
        for key,value in d.items():
            res_d[value]=key
        

        res=[]
        if k==1:

            return [res_d[mx]]
        for j in range(mx+1,-1,-1):
            if j in res_d and k>1:
                k-=1
                res.append(res_d[j])
        return res
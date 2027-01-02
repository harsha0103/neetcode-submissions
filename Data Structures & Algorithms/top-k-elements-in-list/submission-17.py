from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=defaultdict(int)
        for i in nums:
            d[i]+=1        
        res_d=[[]for _ in range(len(nums)+1)]
        
        for key,value in d.items():
            res_d[value].append(key)
        
        res=[]

        while k>0:
            if len(res_d[-1])==0:
                res_d.pop()
                continue 
      
            else:
                temp=res_d[-1].pop()
                k-=1
                res.append(temp)
        return res
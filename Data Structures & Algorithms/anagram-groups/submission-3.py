from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=defaultdict(list)

        for s in strs:
            arr=[0]*26
            for i in s:
                arr[ord('a')-ord(i)]+=1
            
            result[tuple(arr)].append(s)
        
        return list(result.values())
    

    



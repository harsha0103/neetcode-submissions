class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arr1,arr2=[0]*26,[0]*26

        for i in s:
            arr1[ord('a')-ord(i)]+=1
        for j in t:
            arr2[ord('a')-ord(j)]+=1
            
        for i in range(26):
            if arr1[i]!=arr2[i]:
                return False
        
        return True
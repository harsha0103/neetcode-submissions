class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        arr1=[0]*26

        for i in range(len(s)):
            arr1[ord('a')-ord(s[i])]+=1
            arr1[ord('a')-ord(t[i])]-=1
        
        for i in arr1:
            if i!=0:
                return False
        return True


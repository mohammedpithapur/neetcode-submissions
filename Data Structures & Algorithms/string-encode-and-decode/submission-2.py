class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for i in strs:
            res+=str(len(i))+"#"+i
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        ans=[]
        l=0
        while l<len(s):
            j=l
            while s[j] != "#" :
                j+=1
            lent=int(s[l:j])
            ans.append(s[j+1:lent+j+1])
            l=j+1+lent
        return ans
        



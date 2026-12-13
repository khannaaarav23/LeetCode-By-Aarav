class Solution:
    def shift(self, prev, x):
        a = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

        for i in range(len(a)):
            if a[i] == prev:
                return a[i+x] 

    def replaceDigits(self, s: str) -> str:        
        arr = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        ans = ""

        for i in range(len(s)):
            if s[i] not in arr and i != 0:
               ans += self.shift(s[i-1],int(s[i]))
               
            else:
                ans += s[i]

        return ans
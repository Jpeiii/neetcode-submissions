class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {len(s):1}

        def dfs(x):
            if x in memo:
                return memo[x]
            
            if s[x] == "0":
                return 0
            
            res = dfs(x+1)
            if (x+1<len(s)) and (s[x] == "1" or
                (s[x] == "2" and s[x+1] in "0123456")
            ):
                res += dfs(x+2)
            
            memo[x] = res
            
            return res
        
        return dfs(0)
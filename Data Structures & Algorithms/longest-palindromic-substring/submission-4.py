class Solution:
    def longestPalindrome(self, s: str) -> str:
        resstr = ""
        reslen = 0 

        if len(s) == 1:
            return s

        for i in range(len(s)):
            l = i
            r = i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                lenOfIntermediateString = len(s[l:r+1])
                if lenOfIntermediateString > reslen:
                    reslen = lenOfIntermediateString
                    resstr = s[l:r+1]
                l -= 1
                r += 1
            l = i
            r = i+1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                lenOfIntermediateString = len(s[l:r+1])
                if lenOfIntermediateString > reslen:
                    reslen = lenOfIntermediateString
                    resstr = s[l:r+1]
                l -= 1
                r += 1
        return resstr



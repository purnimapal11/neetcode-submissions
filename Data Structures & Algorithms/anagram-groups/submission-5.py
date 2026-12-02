class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mydict = {}

        for x in strs:
            og = x 
            new = "".join(sorted(x))
            if new in mydict:
                mydict[new].append(og)
            else:
                mydict[new] = [og]
        

        ans = []
        for key, val in mydict.items():
            ans.append(val)
        return ans
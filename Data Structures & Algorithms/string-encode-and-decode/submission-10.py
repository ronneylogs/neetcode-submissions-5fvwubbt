class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""


        # for each string
        for s in strs:
            # get length of string
            length = str(len(s))

            # add the "length#string"
            res = res + length+"#"+s

        return res




    


    def decode(self, s: str) -> List[str]:
        num = ""
        ret = []

        i = 0
        while i < len(s):
            numString = ""

            while s[i]!="#":
                numString = numString + s[i]
                i += 1
            
            num = int(numString)
            i +=1
            ret.append(s[i:i+num])

            i += num

        return ret




   
            
# ["snake","ate","fat"]

# "4#snake3#ate3#ate"


# Decoding
# For each string, read the number until we hit a #
class Solution:

    def encode(self, strs):
        #1. loop through the string and encode each one
        #2. start with a number representing the length of the string,
        #3. followed by a separator character
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res


            


    def decode(self, str):
        res, i = [], 0

        while i < len(str):
            j = i
            while str[j] != "#":
                j+=1
            length = int(str[i:j])
            res.append(str[j + 1 : j + 1 + length])
            i = j + 1 + length #beginning of the next string

        return res




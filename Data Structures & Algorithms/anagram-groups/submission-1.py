class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupedAnagrams = {}
        #key = sorted string, value = list of strings that are anagrams
        #example: act and cat are anagrams-> {act: [act, cat], etc...}

        for i in range(len(strs)):
            word  = strs[i]
            sortedWordList = sorted(word)
            sortedWord = "".join(sortedWordList)

            if sortedWord in groupedAnagrams:
                groupedAnagrams[sortedWord].append(word)
            else:
                groupedAnagrams[sortedWord] = [word]
        
        res = []
        for key, value in groupedAnagrams.items():
            res.append(value)
        
        return res
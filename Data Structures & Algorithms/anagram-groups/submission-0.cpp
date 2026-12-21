class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        //use a hashmap to keep track of unique strings that were checked
          //key = the string
          //value = vector<string>->all the anagrams for the particular string
        //declare a vector<vector<string>>
        //loop through the vector
           //sort the current string being looked at
           //check if the sorted string is in the hashmap
             //if it is->then it's an anagram, then add to the hashmap
        
        unordered_map<string, vector<string>> allAnagrams;
        vector<vector<string>> result;
        for(int i = 0; i < strs.size(); i++){
            string originalString = strs[i];
            string sortedStr = strs[i];
            sort(sortedStr.begin(), sortedStr.end());

            if(allAnagrams.count(sortedStr) == 1){
                allAnagrams[sortedStr].push_back(originalString);
            }
            else{
                 allAnagrams[sortedStr].push_back(originalString);
            }
           
        }
        for (const auto& pair : allAnagrams) {
           //add the sublist to the overall list (result)
           result.push_back(pair.second);
            
        }
    
    return result;
    }
};

class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        //declare a map where the key = number
        //value = frequency count of the number
        //loop throught the vector and keep track of each number's
        //count and update hashmap
        //use bucket sort algorithm-> index = count of each value, value =
        //numbers that have that have the count
        vector<vector<int>> freq(nums.size() + 1); 
        unordered_map<int, int> counts;

        for(int n : nums){
            counts[n]= 1 + counts[n];
        }

        for(const auto& entry: counts){
            freq[entry.second].push_back(entry.first);
        }

        vector<int> res;
        for(int i = freq.size() - 1; i > 0; i--){
            for(int n : freq[i]){
                res.push_back(n);
                if(res.size() == k){
                    return res;
                }
            }
        }

        return res;


    }
};

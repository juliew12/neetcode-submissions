class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> differences;
        vector<int> indices;
        for(int i = 0; i < nums.size(); i++){
            int difference = target - nums[i];
            if(differences.count(difference) == 1){
                return {differences[difference], i};
            }
            differences[nums[i]] = i;

        }
        return indices;
    }
    
};

#include <set>
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> uniqueNums;
        for(int i = 0; i < nums.size(); i++){
            if(uniqueNums.count(nums[i]) == 0){
                uniqueNums.insert(nums[i]);
            }
            else{
               return true;
            }
        }
        return false;
    }
};
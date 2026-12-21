class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        //initialize boolean
        bool hasDuplicate = false;
        //declare set of ints
        set<int> uniqueNums;
        //loop through nums
        for(int i = 0; i < nums.size(); i++){
             //check if number is in set
             int currNum = nums[i];
             if(uniqueNums.count(currNum) == 1){
                 //if it is: return true;
                return true;

             }
            //if not: add the number to the set
            uniqueNums.insert(currNum);

        }
        return hasDuplicate;
         
    }
};
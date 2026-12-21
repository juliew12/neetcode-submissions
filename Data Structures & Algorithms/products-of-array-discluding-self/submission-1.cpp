class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int product = 1;
        int zeroCount = 0;
    
        for(int i = 0; i < nums.size(); i++){
            if(nums[i] == 0){
                zeroCount++;
            }
            else{
               product *= nums[i];
            }
        }

        vector<int> products;
        for(int j = 0; j < nums.size(); j++){
            int currNum = nums[j];
            int currProduct = 0;

            if(zeroCount == 0){
                 currProduct = product / currNum;
            }
            else if(zeroCount == 1 && currNum == 0){
                currProduct = product;
            }
            else{
                currProduct = 0;
            }
            products.push_back(currProduct);
        }

        return products;

    }
   
};
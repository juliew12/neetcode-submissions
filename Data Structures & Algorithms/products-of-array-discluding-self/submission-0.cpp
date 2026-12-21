class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int product = 1;
        int zeroCount = 0;
        vector<int> products;
        for(int i = 0; i < nums.size(); i++){
            if (nums[i] != 0) product *= nums[i];
            else zeroCount++;
        }

        for(int j = 0; j < nums.size(); j++){
            int currNum = nums[j];
            int currProduct;
            if (zeroCount > 1) currProduct = 0;
            else if (zeroCount == 1) currProduct = (currNum == 0) ? product : 0;
            else currProduct = product / currNum;
            products.push_back(currProduct);
        }

        return products;

    }
   
};

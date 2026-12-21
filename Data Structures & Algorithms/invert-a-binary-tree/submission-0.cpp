/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    TreeNode* invertTree(TreeNode* root) {
        //use a DFS (preorder or postorder) to solve the problem recursively
        if(root == nullptr){
            return root;
        }
        //swap the left and right child of the root
        TreeNode* temp = root->left;
        root->left = root->right;
        root->right = temp;

        //recursively invert the subtrees
        root->left = invertTree(root->left);
        root->right = invertTree(root->right);
        return root;
    }
};

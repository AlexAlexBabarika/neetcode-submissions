#include <cmath>

class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int n = nums.size();
        int* maxEnd = new int[n];
        int* minEnd = new int[n];
        maxEnd[0] = minEnd[0] = nums[0];
        int res = nums[0];

        for (int i = 1; i < n; i++) {
            int x = nums[i];

            int a = maxEnd[i - 1] * x;
            int b = minEnd[i - 1] * x;

            maxEnd[i] = max(x, max(a, b));
            minEnd[i] = min(x, min(a, b));
            
            res = max(res, maxEnd[i]);
        }

        delete[] maxEnd;
        delete[] minEnd;

        return res;
    }
};

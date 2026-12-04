class Solution {
public:
    int hammingWeight(uint32_t n) {
        // 100011100
        
        uint8_t counter = 32;
        uint8_t ones {0};

        while (counter > 0) {
           if (n & 0b1 == 0b1) {
                ++ones; 
           } 
           n = n >> 1;
           --counter;
        }

        return ones;
    }
};

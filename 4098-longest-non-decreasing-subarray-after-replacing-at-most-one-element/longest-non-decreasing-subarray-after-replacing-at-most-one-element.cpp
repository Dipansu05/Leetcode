class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n=nums.size();
        if(n==1) return 1;
        vector<int> longestEnd(n), longestStart(n);
        longestEnd[0]=1;
        for(int i=1;i<n;i++){
            if(nums[i]>=nums[i-1]) longestEnd[i]=longestEnd[i-1]+1;
            else longestEnd[i]=1;
        }
        longestStart[n-1]=1;
        for(int i=n-2;i>=0;i--){
            if(nums[i]<=nums[i+1]) longestStart[i]=longestStart[i+1]+1;
            else longestStart[i]=1;
        }
        int ans{0};
        ans=longestStart[1]+1;
        for(int i=1;i<nums.size()-1;i++){
            if(nums[i-1]<=nums[i+1]){
                ans = max(ans, longestEnd[i-1]+longestStart[i+1]+1);
            }else ans = max({ans, longestEnd[i-1]+1, longestStart[i+1]+1});
        }

        ans = max(ans, longestEnd[nums.size()-2]+1);
        return ans;
    }
};
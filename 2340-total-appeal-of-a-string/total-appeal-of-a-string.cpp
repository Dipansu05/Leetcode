class Solution {
public:
    typedef long long ll;
    long long appealSum(string s) {
        vector<int> last(26, -1);
        int n=s.size();
        ll result=0;
        for(int i=0;i<n;i++){
            int ch=s[i]-'a';
            int leftstart=i-last[ch];
            int endright=n-i;
            result += 1LL*leftstart*endright;
            last[ch]=i;
        }
        return result;
    }
};
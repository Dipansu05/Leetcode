class Solution {
public:
    int flipLights(int n, int press) {
        n=min(3,n);
        if(press==0) return 1;
        if(press==1){
            int arr[]={2,3,4};
            return arr[n-1];
        }
        if(press==2){
            int arr[]={2,4,7};
            return arr[n-1];
        }
        int arr[]={2,4,8};
        return arr[n-1];
    }
};
class Solution {
    public int minSubArrayLen(int target, int[] nums) {

        int l = 0;
        int sum = 0;
        int min_length = Integer.MAX_VALUE;
        for(int r=0;r<nums.length;r++){
            sum=sum+nums[r];
            while(sum>=target){
                if(r-l+1 < min_length){
                    min_length = r-l+1;
                }
                sum=sum-nums[l];
                l=l+1;
            }
        } 
        if(min_length == Integer.MAX_VALUE){
            return 0;
        }
        return min_length;
        
    }
}
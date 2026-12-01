class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        c=0
        def is_sorted(nums):
            if len(nums)==1:
                return True
            f=False
            for i in range(1,len(nums)):
                if nums[i]>=nums[i-1]:
                    f=True
                else:
                    f=False
                    break
            if f:
                return True
            return False
        while is_sorted(nums)!=True:
            n=len(nums)
            mini=float('INF')
            j=0
            for i in range(1,n):
                s=nums[i]+nums[i-1]
                if mini>s:
                    mini=s
                    j=i-1
            nums[j]=mini
            nums.pop(j+1)
            c+=1
        return c
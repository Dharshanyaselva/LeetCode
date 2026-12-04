class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix = []
        prefix.append(nums[0])
        suum = nums[0]

        for x in range(1,len(nums)):
            suum += nums[x]
            prefix.append(suum)
        
       

        left = 0
        right = prefix[len(prefix)-1]

        for i in range(len(nums)):
            if left == (right - nums[i] - left) :
                return i
            else:
                left += nums[i]

        return -1
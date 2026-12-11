class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        #bounds
        l = 0
        r = len(nums) # +1 past 

        while l < r:
            m = l + (r - l) // 2 # centro del subarray
            if nums[m] >= target:
                r = m # tagliamo array a dx
            else:
                l = m + 1 #tagliamo array a sx
        
        #loop finisce quanto l e r si sovrappongono
            
        # ora l è il lower bound
        if l < len(nums) and nums[l]==target:
            return l
        
        return -1


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # two cases, either in the left half or the right

        # left half: 3 cases with in the left half, the first cause you to look in the right side
        # if nums[mid] < target: 
        # e.i [2,3,4,0,1] T = 0 and mid is 4, case where maybe bigger numbers are to the right
        #   l = mid + 1
        # if nums[l] > target: 
        # smaller numbers are wrapped around the right side e.i T = 0 and nums[l] = 2
        #   l = mid + 1
        # if nums[mid] > target and nums[l] < target e.i T = 3 and nums[mid] = 4, target between mid and nums[l]
        #   stay in the left side

        #right half: 3 cases again, two result in same thing - looking left
        # if nums[mid] > target: e.i [61,2,3,4,5] T = 1 nums[mid] = 2 
        #   r = mid - 1
        # if target > nums[r]: e.i T = 6 and nums[r] = 5, then clearly there is nothing bigger on the right - go left
        #   r = mid - 1
        # if nums[mid] < target and target < nums[r] e.i nums[mid] - makes sense the target is inbetween mid and num[r]
        #   l = mid + 1
        l, mid = 0,0
        r = len(nums) - 1
        if len(nums)  <  2:
            if nums[0] == target:
                return nums[0]
        
        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] > target: # left side

                if nums[mid] < target or nums[l] > target:
                    l =  mid + 1
                else:
                    r = mid - 1
            else:

                if nums[mid] > target or nums[r] < target:
                    r = mid - 1
                else:
                    l = mid + 1
        return -1










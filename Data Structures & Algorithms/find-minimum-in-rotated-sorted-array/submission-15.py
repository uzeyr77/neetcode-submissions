class Solution:
    def findMin(self, nums: List[int]) -> int:
        # consider whether in the left side or the right side
        
        # case 1: in left side
        # the smallest number in the leftside is always left most digit
        # if nums[l] < nums[mid] -> right side
        # if nums[l] > nums[mid] -> stay if left

        # case 2: in right side
        # smallest is the number on the pivot
        # if nums[mid] > nums[l] go to the left side
        # if nums[mid] < nums[l] stay in the right


        l, mid = 0,0
        r = len(nums) - 1
        curr_smallest = nums[0]

        if len(nums) < 2:
            return nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                curr_smallest = min(curr_smallest, nums[l])
                break
            mid = (l+r) // 2
            curr_smallest = min(curr_smallest, nums[mid])
            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
            
        return curr_smallest

                

            
            
        


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # binary search
        # compare nums[mid] to the left most item 
        # in the left half if mid is greater than nums[0], in the right half if not 

        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] > nums[l]: # left side
                if nums[mid] > target:
                    if nums[l] <= target:
                        binary_search(0, mid, target, nums)
                    else: # then number is in the right side
                        binary_search(mid + 1, r, target, nums)
                else: # e.i mid being number 6 [4,5,6,7,1,2] and target being 7
                    binary_search(mid + 1, r, target, nums)
            else: # right side
                if nums[mid] > target: # search right side
                    binary_search(mid + 1, r, target, nums)

            
def binary_search(low: int, high: int, secret: int, nums: list[int]) -> int:
    while low <= high:
        mid = low + (high - low) // 2
        
        if nums[mid] == secret:
            return mid
        elif mid < secret:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1






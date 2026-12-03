class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers) < 3:
            if ((numbers[0] + numbers[1]) == target) and numbers[0] < numbers[1]:
                return [1,2]
        

        # is in increasing order --> binary search
        # match = target - nums[i], do binary search on numbers from i to n and see if nums[j] == match
        # since its in increasing this insures nums[i] < nums[j] which satisfies the condition

        # looked at explanation
        l = 0
        r = len(numbers) -1 
        while l <= r:
            sum = numbers[l] + numbers[r]

            if sum > target:
                r -= 1
            elif sum < target:
                l += 1
            else:
                return [l+1,r+1]
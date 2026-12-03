class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers) < 3:
            if ((numbers[0] + numbers[1]) == target) and numbers[0] < numbers[1]:
                return numbers
        

        # is in increasing order --> binary search
        # match = target - nums[i], do binary search on numbers from i to n and see if nums[j] == match
        # since its in increasing this insures nums[i] < nums[j] which satisfies the condition

        
         
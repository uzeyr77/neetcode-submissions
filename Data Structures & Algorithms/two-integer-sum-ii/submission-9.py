class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers) < 3:
            if ((numbers[0] + numbers[1]) == target) and numbers[0] < numbers[1]:
                return [1,2]
        

        # is in increasing order --> binary search
        # match = target - nums[i], do binary search on numbers from i to n and see if nums[j] == match
        # since its in increasing this insures nums[i] < nums[j] which satisfies the condition

        l = 0
        r = len(numbers) - 1
        match = 0
        mid = 0
        for i in range(len(numbers)):
            match = target - numbers[i]
            while l <= r:
                mid = ((l + i + 1) + r) // 2
                if numbers[mid] == match:
                    return [i+1,mid+1]
                elif numbers[mid] > match:
                    r = mid - 1
                elif numbers[mid] < match:
                    l = mid + 1

        return [i+1, mid+1]
         
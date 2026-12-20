class Solution:
    def twoSum(self, numbers, target):
        l, r = 0, len(numbers) - 1
        while numbers[l] + numbers[r] != target: (l := l + 1) if numbers[l] + numbers[r] < target else (r := r - 1)
        return [l + 1, r + 1]
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        indexes = []
        l, r = 0, len(numbers) - 1 
        while True:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                indexes.append(l + 1)
                indexes.append(r + 1)
                return indexes


        

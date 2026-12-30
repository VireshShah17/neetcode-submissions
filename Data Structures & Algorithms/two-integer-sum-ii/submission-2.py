class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        front, back = 0, len(numbers) - 1

        while front < back:
            sum = numbers[front] + numbers[back]
            
            if sum < target:
                front += 1
            elif sum > target:
                back -= 1
            else:
                return [front + 1, back + 1]
        
        return []
        
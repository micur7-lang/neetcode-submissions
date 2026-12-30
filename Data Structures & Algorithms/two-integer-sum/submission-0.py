class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  #Stores {number: index} for numbers we've already visited
        
        for i, num in enumerate(nums): # i = count/index, num = values

            complement = target - num  # The exact number we need to reach target
            
            if complement in seen:     # O(1) instant lookup!
                return [seen[complement], i]
                
            seen[num] = i              # Save current number and its index for later

#Trace with nums = [2, 7, 11, 15], target = 9:

#i = 0, num = 2: We need 9 - 2 = 7. Is 7 in seen? No (seen is {}). So we save seen[2] = 0.

#i = 1, num = 7: We need 9 - 7 = 2. Is 2 in seen? Yes! (seen[2] is 0). We immediately return [0, 1].
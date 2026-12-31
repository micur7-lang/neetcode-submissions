#class Solution:
 #   def replaceElements(self, arr: List[int]) -> List[int]:
  #      maxi = 0
   #     for i in range(len(arr)-1):
    #        maxi = max(arr[i+1:])
     #       arr[i] = maxi

      #  arr[-1] = -1
       # return arr

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        right_max = -1
        for i in range(len(arr) - 1, -1, -1):
            new_max = max(right_max, arr[i])
            arr[i] = right_max
            right_max = new_max
        return arr
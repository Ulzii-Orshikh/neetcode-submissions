class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers) == 2 : return [1,2]
        
        left = 0
        right = len(numbers) - 1

        while left < right: 
            print (left) 
            print (right)
            
            sum1 = numbers[left] + numbers[right]
            print (sum1)
            if sum1 == target: return [left + 1,right + 1]

            if  sum1 < target: 
                print("increase")
                left = left + 1
            else:
                print("decrease")
                right = right - 1
            print ("next") 
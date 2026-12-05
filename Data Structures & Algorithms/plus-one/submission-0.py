class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        #Traverse from right to left in reverse 
        for i in range(len(digits) - 1, -1, -1):
            #If current digit is less than 9
            if digits[i] < 9:
                #Increment the number by 1 and return 
                digits[i] += 1
                return digits
            #if current digit is 9
            else:
                #Update the digit to 0 
                digits[i] = 0
                continue
        #If every digit in the array is 9, return a new array with 1 at index 0
        return [1] + digits
class Solution:
    def isHappy(self, n: int) -> bool:
        #Define a function to transform an integer to the sum of squares of its digits 
        def sum_of_square(n):
            total = 0
            while n > 0:
                #Extract the last digit 
                digit = n % 10
                total += digit ** 2
                #Remove the last digit 
                n //= 10
            return total 

        #Initialise the slow and fast pointer 
        slow = n
        fast = n 

        while True:
           slow = sum_of_square(slow)
           fast = sum_of_square(sum_of_square(fast)) 

           if slow == fast:
            #Check whether the value they meet at is 1 
            if slow == 1:
                return True
            else:
                
                return False 



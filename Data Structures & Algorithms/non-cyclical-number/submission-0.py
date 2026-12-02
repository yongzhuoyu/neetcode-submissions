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
        # slow = n
        # fast = n 
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum_of_square(n)
        return n == 1

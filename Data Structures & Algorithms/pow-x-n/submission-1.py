class Solution:
    def myPow(self, x: float, n: int) -> float:
        #If n is negative, invert x and and convert n to a positive exponent 
        if n < 0:
            x = 1/x
            n = -n

        #Define a helper
        def helper(n):
            #Base case: when exponent is 0 
            if n == 0:
                return 1 
            
            #Recursively halving the exponent until we reach the base case
            #half stores the result of every recursive subproblem
            half = helper(n // 2)

            #If exponent is even, calculate the result using half for each previous call by squaring half
            if n % 2 == 0:
                result = half * half
            else:
                #If exponent is odd, multiple by x once more 
                result = half * half * x
            return result

        return helper(n)


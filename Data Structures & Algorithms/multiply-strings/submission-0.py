class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m = len(num1)
        n = len(num2)
        result = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                #Convert the individual characters to digit and multiply the digits 
                digit1 = int(num1[i])
                digit2 = int(num2[j])
                total = digit1 * digit2 + result[i + j + 1]
 

                #Store the ones digit at the ones place in result 
                result[i + j + 1] = total % 10

                #Add the carry to result[i + j]
                result[i + j] += total // 10

        i = 0
        while i < len(result) and result[i] == 0:
            i += 1 
        result = result[i:]

        result_str = "".join(str(d) for d in result)
        return result_str


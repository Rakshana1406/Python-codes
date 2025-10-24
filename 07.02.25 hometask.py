#Question 1

def number_word(s):  
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]  
    ten_one = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",  
             "Sixteen", "Seventeen", "Eighteen", "Nineteen"]  
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]  
    thousands = ["", "Thousand", "Million"] 
 
    if s == 0:  
        return "Zero" 
 
    def hundred(num): 
        if num < 10: 
            return ones[num] 
        elif num < 20: 
            return ten_one[num - 10] 
        elif num < 100: 
            return tens[num // 10] + (" " + ones[num % 10] if num % 10 != 0 else "") 
        else: 
            return ones[num // 100] + " Hundred" + (" " + hundred(num % 100) if num % 100 != 0 else "") 
     
    output = "" 
    index = 0 
    while s > 0: 
        if s % 1000 != 0: 
            output = hundred(s % 1000) + " " + thousands[index] + " " + output 
        s //= 1000 
        index += 1 
    return output.strip() 
num = int(input()) 
print(number_word(num))


#Question 2

def trailing_zeros(s):
    count = 0 
    while s >= 5:
        s //= 5 
        count += s
        return count 
s = int(input("Enter a number : "))
result=trailing_zeros(s)
print(result) 

## Fibonacci number using for loop 
num1 = 0 
num2= 1 

for i in range(10):

     Fibonacci = num1 + num2

     print(Fibonacci)

     num1 = num2 
     num2 = Fibonacci


## Fibonacci number using for Recursive function 



count = 0


def fibonacci(num1, num2):
    global count
    if (num1 == 0 or num1 < 0) and (num2 == 0 or num2 < 0):
          return "Both numbers can't be less than 0 or a nagative number"

    if count <= 19:

        Fibonacci = num1 + num2
        print(Fibonacci)
        count += 1
        num1 = num2 
        num2 = Fibonacci
        fibonacci(num1, num2)
    else:
        return 

print(fibonacci(1,0))       
    
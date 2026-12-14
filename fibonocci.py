def fibonacci(n):
    a,b = 0,1
    for _ in range(n):
        a,b= b,a+b
    return a

n = int(input("Enter a number: "))
print("Fibonacci sequence:",fibonacci(n))

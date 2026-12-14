#a = int(input("Enter a value: "))
#sum = 0
#while a > 0:
#    sum += a % 10
#    a //= 10
#print(sum)
def sum_1_to_n(n):
    return n*(n+1)//2
n=int(input("Enter a value for n: "))
print("Sum of 1 to n is:", sum_1_to_n(n))
n=int(input("Enter a number: "))
factors = []
for i in range(1, n + 1):
    if n % i == 0:
        factors.append(i)
print("Factors of", n, "are:", factors)
print("first 5 multiples of", n, "are:", [n * i for i in range(1, 6)])
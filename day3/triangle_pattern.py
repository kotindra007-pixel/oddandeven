r=int(input("Enter number of rows: "))
c=int(input("Enter number of columns: "))
for i in range(r):
    for j in range(i,c):
        print("*", end=" ")
    print()
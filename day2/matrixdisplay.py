rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("enter matrix rows")
matrix = [list(map(int, input().split())) for _ in range(rows)]

print("matrix is:")
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()
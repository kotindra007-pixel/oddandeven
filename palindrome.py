n=int(input("Enter a number: "))
print("Palindrome" if str(n) == str(n)[::-1] else "Not a Palindrome")
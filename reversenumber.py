num =input("Enter a number:")
rev=0
for i in num[::-1]:
    rev=rev*10+int(i)
if int(num)==rev:
    print("The number is a palindrome",num)
    print("Reverse:",rev)
else:
    print("The number is not a palindrome",num)
    print("Reverse:",rev)


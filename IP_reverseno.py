num=int(input("Enter a number:"))
original=num
rev=0
while num>0:
    digit=num%10
    num=num//10
    rev=rev*10+digit
if rev==original:
    print("Number is palindrome")   
else:                               
    print("Number is not palindrome")
print("Reversed number is:", rev)

num=int(input("Enter a number:"))
sum=0
for i in range(1,num):
    if num%i==0:
        sum+=i
print("Sum of factors is:",sum)
if sum==num:
    print("Number is perfect")
else:
    print("Number is not perfect")
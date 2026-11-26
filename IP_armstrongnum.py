num=int(input("Enter a num:"))
original=num
total=0
digits=len(str(num))
while num>0:
    digit=num%10
    total=total+digit**digits
    num=num//10
print(total)
if total==original:
    print("number is armstrong")
else:
    print("number is not armstrong")
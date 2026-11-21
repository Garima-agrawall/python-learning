count_p=0
count_n=0
count_z=0
for i in range(1, 11):
    num = int(input("Enter a number: "))
    if num > 0:
        count_p += 1
    elif num < 0:
        count_n += 1
    else:
        count_z += 1

print("Positive numbers:", count_p)
print("Negative numbers:", count_n)
print("Zeroes:", count_z)
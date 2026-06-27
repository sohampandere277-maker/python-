# Create a student information program
name = input("enter your name:")
age = int (input("enter your age:"))
sub1 = int(input("enter marks of sub1:"))
sub2 = int(input("enter marks of sub2:"))
sub3 = int(input("enter marks of sub3:"))
avg=(sub1+sub2+sub3)/3
print(avg)
if avg>=40:
    print("pass")
else:
    print("fail")
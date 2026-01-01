#24331A05D4
#Minimum and Maximum of 3 numbers
num1=int(input("Enter a number:"))
num2=int(input("Enter another number:"))
num3=int(input("Enter one more number:"))
if((num1>num2)&(num1>num3)):
    print(num1,"is maximum")
    if(num2<num3):
        print(num2,"is minimum")
    else:
        print(num3,"is minimum")
elif(num2>num3):
    print(num2,"is maximum")
    if(num3<num1):
        print(num3,"is minimum")
    else:
        print(num1,"is minimum")
else:
    print(num3,"is maximum")
    if(num1<num2):
        print(num1,"is minimum")
    else:
        print(num2,"is minimum")
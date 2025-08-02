#Fibonacci checker
print('Welcome to the python fibonacci checker!')
n= int(input("Enter a number you want: "))
a=0
b=1
print("Your fibonnaci sequence: ")
for i in range(n):
    print(a, end=" ")
    c=a+b
    a=b
    b=c



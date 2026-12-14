#6.Print numbers from 1 to 10 using a for loop.
for i in range(1,11):
    print(i);
#7.Print numbers from 10 to 1 in reverse order.
for i in range (10,0,-1):
    print(i);
#8.Print the multiplication table of a number entered by the user.
for i in range(1,11):
    a=int(input("enter the number for multiplication table:"));
print(a,"*",i,"=",a*i);
#9.Calculate the sum of the first N natural numbers.
n=int(input("enter the  first number for the sum of all the first N natural numbers:"));
sum=0;
for i in range(0,n+1):
    sum=sum+i;
    print("the sum of the first N natural number is:",sum);
    break;
#10.Print all even numbers between 1 and 100.
for i in range (1,101):
    if i%2==0:
        print(i);
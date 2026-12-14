# #11.Calculate the factorial of a number.
# n=int(input("enter the number  for the factorial:"));
# fact=1;
# for i in range(1,n+1):
#  fact=fact*i;
# print("the factorial of the number is:",fact);
# #12.Count how many digits are present in a number.
# n= int(input("enter the number for counting the digits:"));
# count=0;
# while n>0:
#     n=n/10;
# count=count+1;
# print("the present value of thr digit is:",count);
#13.Reverse a number.
# n=int(input("enter the number for the reverse:"));
n=9876;
rev=0;
while n>0:
    remender=n%10;
rev=rev+remender;
n=n/10;
print("the reverse of the value:",rev);
#14.Check whether a number is prime or not.
a=int(input("enter the number for checkin is it prime or not:"));
is_prime=True;
for i in range(2,a):
    if a%i==0:
        is_prime=False;
        break;
if is_prime:
    print("the number is prime");
else:
    print("the number is not prime");
#15.Print the Fibonacci series up to N terms.
N=int(input("enter the number of terms for the Fibonacci series:"));
a, b = 0, 1;
for _ in range(N):
    print(a, end=" ");
    a, b = b, a + b;

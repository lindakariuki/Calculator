#A program to check whether a number is a prime number

choice = int(input("Enter a number: "))
if choice > 1:
 for i in range (2,choice):
     if choice % i == 0:
         print(choice,"is not a prime number")
         break

     else:
         print(choice,"is a prime number")


'''Leap Year Checker

Write a program to check whether a given year is a leap year.

Rules:
- If divisible by 400, it is a leap year.
- If divisible by 100 but not 400, it is not a leap year.
- If divisible by 4 but not 100, it is a leap year.
- Otherwise, it is not a leap year.
Expected output:
Enter year: 2024
Leap year'''

year=int(input("enter the year: "))

if year % 400 ==0:
    print("leap year")
elif year %100==0:
    print("not leaf year")
elif year %4==0:
    print("leap year")
else:
    print("not leaf year")
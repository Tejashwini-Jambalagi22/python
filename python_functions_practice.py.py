'''Create a function called greet() that accepts a person's name and prints a welcome message.'''

'''name=input("enter name: ")

def greet(name):
    print("Welcome",name)

greet(name)'''

'''Create a function called largest() that accepts three numbers and returns the largest number.'''

num1=int(input("enter frist number: "))
num2=int(input("enter second number: "))
num3=int(input("enter third number: "))


def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

result = largest(num1, num2, num3)

print("Largest number is:", result)
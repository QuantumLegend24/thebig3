import numpy as np

def linear_equation(a,b,x):
    y=(a*x)+b
    return y

def quadratic_equation(a,b,c,x):
    y=(a*(x**2))+(b*x)+c
    return y

def cubic_equation(a,b,c,d,x):
    y=(a*(x**3))+(b*(x**2))+(c*x)+d
    return y

bruh_type=input("Enter equation type: (linear/quadratic/cubic): ")

x_values=np.arange(0,11)

if bruh_type=="linear":
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(linear_equation(a, b, x_values))

elif bruh_type=="quadratic":
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    c=int(input("Enter c: "))
    print(quadratic_equation(a,b,c,x_values))

elif bruh_type=="cubic":
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    c=int(input("Enter c: "))
    d=int(input("Enter d: "))
    print(cubic_equation(a,b,c,d,x_values))

else:
    print("Invalid equation type, type next time correctly plz...")

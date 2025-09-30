def greeting(name,msg):
    outcome = f"Hi {msg}, I am {name}" 
    return  outcome

f_name = input("Enter your name:")
greet =  input("Enter your msg:")

intro = greeting(f_name,greet)
print(intro)


#Calculator

def add(a,b):
    return a + b

def Substract(a,b):
    return a - b

def Multyply(a,b):
    return a * b

def Divide(a,b):
    return a / b

def calculator(a,b):
    operator = input("Enter our oprator(+,-,*,/):")
    if operator == "+":
        print(add(a,b))
    elif operator == "-":
        print(Substract(a,b))        
    elif operator == "*":
        print(Multyply(a,b))
    elif operator == "/":
        print(Divide(a,b))
    else:
        print("Enter right oprator")

num1 = int(input("Enter Number 1 :"))
num2 = int(input("Enter Number 2 :"))

calculator(num1,num2)
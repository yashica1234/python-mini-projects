a=int(input("enter first number:"))
b=int(input("enter second number:"))
o=input("enter operation:")
match o:
    case "+":
        print(a+b)
    case "-":
        print(a-b)
    case "*":
        print(a*b)
    case "/":
        print(a/b)

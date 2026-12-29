def c_to_f(c):
    f=c*9/5+32
    return f
def f_to_c(f):
    c=(f-32)*5/9
    return c
while True:
    choice=input("1)C TO F 2)F TO C:")
    if choice=="1":
        try:
            c=float(input("Enter c:"))
            print("F=",c_to_f(c))
            break
        except ValueError:
            print("Enter a number")
    elif choice=="2":
        try:
            f=float(input("Enter f:"))
            print("C=",f_to_c(f))
            break
        except ValueError:
            print("Enter a number")
    else:
        print("Invalid choice")

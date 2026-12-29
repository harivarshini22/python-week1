def num(n):
    count=0
    for i in range(1,n):
        if(n%i==0):
            count+=1
    if(count==1):
        print("It is prime")
    else:
        print("Not a prime")
    if(n%2!=0):
        print("It is odd")
    else:
        print("It is even")
while True:
    try:
        num(int(input("Enter number")))
        break
    except ValueError:
        print("Enter a valid whole number")
        



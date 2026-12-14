from Artithmatic import Addition,Substraction

def main():
    Val1 = int(input("Enter 1st Number : "))
    Val2 = int(input("Enter 2nd Number : "))

    sum = Addition(Val1,Val2)
    print("Addition :", sum)

    sub = Substraction(Val1,Val2)  
    print("Substraction :", sub)

if __name__== "__main__":
    main()
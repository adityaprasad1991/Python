import Artithmatic

def main():
    Val1 = int(input("Enter 1st Number : "))
    Val2 = int(input("Enter 2nd Number : "))

    sum = Artithmatic.Addition(Val1,Val2)
    print("Addition :", sum)

    sub = Artithmatic.Substraction(Val1,Val2)  
    print("Substraction :", sub)

if __name__== "__main__":
    main()  
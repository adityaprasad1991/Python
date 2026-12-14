import Artithmatic as AR #give topen name for use 

def main():
    Val1 = int(input("Enter 1st Number : "))
    Val2 = int(input("Enter 2nd Number : "))

    sum = AR.Addition(Val1,Val2)
    print("Addition :", sum)

    sub = AR.Substraction(Val1,Val2)  
    print("Substraction :", sub)

if __name__== "__main__":
    main()  
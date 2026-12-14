def Addition(No1, No2):
    result = 0
    result = No1 + No2
    return result

def main():
    Val1 = int(input("Enter 1st Number : "))
    Val2 = int(input("Enter 2nd Number : "))
    sum =Addition(Val1,Val2)
    print("Addition :", sum)

if __name__== "__main__":
    main()
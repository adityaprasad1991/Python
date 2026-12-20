def summation(Values):
    sum = 0    
    for x in Values:
            sum = sum + x
    
    return sum

def main():
    data=[]
    size= int(input("Enter Number of Element :"))
    print("Please Enter the ",size," Element :")

    for i in range(size):
        no = int(input())
        data.append(no)

    Ans=summation(data)
    print("Summetino :",Ans)

if __name__ == "__main__":
    main()
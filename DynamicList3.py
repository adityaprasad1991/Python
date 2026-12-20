def main():
    data=[]
    size= int(input("Enter Number of Element :"))
    print("Please Enter the ",size," Element :")

    for i in range(size):
        no = int(input())
        data.append(no)

    sum = 0

    for x in data:
        sum = sum + x

    print("Summation Is :", sum)

if __name__ == "__main__":
    main()
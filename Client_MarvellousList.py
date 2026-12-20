import MarvellousList

def main():
    data=[]
    size= int(input("Enter Number of Element :"))
    print("Please Enter the ",size," Element :")

    for i in range(size):
        no = int(input())
        data.append(no)

    Ans=MarvellousList.summation(data)
    print("Summatino :",Ans)

if __name__ == "__main__":
    main()
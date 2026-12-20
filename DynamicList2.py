def Sumation(values):
    print("Values from Sumemation function :", values)

def main():
    data=[]
    size= int(input("Enter Number of Element :"))
    print("Please Enter the ",size," Element :")
    
    for i in range(size):
        no = int(input())
        data.append(no)

    Sumation(data)   

if __name__ == "__main__":
    main()
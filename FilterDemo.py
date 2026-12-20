def CheckEven(No):
    return(No%2==0)
def main():
    Data = [1,2,3,4,5,6]
    print("Input Data :",Data)

    FData = list(filter(CheckEven,Data))

    print("Filter Data :",FData)

if __name__ == "__main__":
    main()
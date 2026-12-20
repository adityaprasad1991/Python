from functools import reduce

def Addition(a,b):
    return a + b

def CheckEven(No):
    return(No%2==0)

def Incriment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data :",Data)

    FData = list(filter(CheckEven,Data))

    print("Filter Data :",FData)

    MDada = list(map(Incriment,FData))

    print("Map Data :", MDada)

    RData = reduce(Addition,MDada)

    print("Data After Reduce:",RData)

if __name__ == "__main__":
    main()
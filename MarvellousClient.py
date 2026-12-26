from MarvellousTools import *

CheckEven =lambda No:No % 2 == 0
Increment = lambda No: No  + 1
Addition = lambda A,B: A+B

def main():
    Data=[1,2,3,4,5,6,7,8,9]
    
    print("Input Data : ",Data)

    FData= list(FilterX(CheckEven, Data))

    print("Even Values :",FData)#2,4,6,8

    MData = (MapX(Increment,FData))

    print("Increment", MData)# 3,5,7,9

    RData = (ReduceX(Addition,MData))

    print("Data After Reduec", RData)

if __name__ == "__main__":
    main()
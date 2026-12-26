import re

from If_else import No


CheckEven =lambda No:No % 2 == 0

def FilterX(Task,Elements):
    result=[]
    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            result.append(no)

    return result

Increment = lambda No: No  + 1

def MapX(Task, Elements):
    result=[]

    for no in Elements:
        Ret = Task(no)
        result.append(Ret)

    return result

Addition = lambda A,B: A+B

# [3,5,7,9]
def ReduceX(Task, Elements):

    Ret= 0
    
    for no in Elements:
        Ret = Task(Ret,No)

    return Ret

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
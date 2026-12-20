def Addition(No1, No2):# Generice Data Type
    Result = None
    Result = No1 + No2
    return Result

def main():
    Ans = Addition(10,11)
    print(Ans)

    Ans = Addition(10.2,11.05)#lossly copuled data type
    print(Ans)

    Ans = Addition("Jay", "Ganesh")
    print(Ans)

if __name__ == "__main__":
    main()
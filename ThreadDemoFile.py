def SumEven(No):
    Sum = 0

    for i in range(2,No,2):
     Sum = Sum + i

     print("Sum Of Even Numbers : ", Sum)

def SumOdd(No):
    Sum = 0

    for i in range(1,No,2):
     Sum = Sum + i

     print("Sum Of Even Numbers : ", Sum)     
        
def main():
     SumEven(1000000)
     SumOdd(2300000)
    
if __name__ == "__main__":
    main()
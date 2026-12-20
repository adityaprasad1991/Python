def CheckEven(no):
    if(no % 2 == 0):
        return True
    else:
        return False

Result = CheckEven(12)

if(Result == True):
    print("Number Is Even")
else:
    print("Number Is Odd ")

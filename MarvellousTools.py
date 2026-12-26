def FilterX(Task,Elements):
    result=[]
    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            result.append(no)

    return result

def MapX(Task, Elements):
    result=[]

    for no in Elements:
        Ret = Task(no)
        result.append(Ret)

    return result

# [3,5,7,9]
def ReduceX(Task, Elements):

    Ret= 0
    
    for no in Elements:
        Ret = Task(Ret,no)

    return Ret
def Display(*No): #Variable Number Arguments
    print(No)
    print(type(No))
    print(len(No))
    
def main():
    Display(11,90.89,"Pune",True) #Tuple

if __name__ == "__main__":
    main()
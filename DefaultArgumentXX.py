def Area(Radius, Pi=3.14):
    result = None
    result = Pi * Radius*Radius
    return result

def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5, 7.5)
    print(Ans)

    Ans = Area(Pi= 7.5, Radius=10.5)
    print(Ans)
 
if __name__ == "__main__":
    main()
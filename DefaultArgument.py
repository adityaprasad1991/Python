def Area(Radius, Pi):
    result = None
    result = Pi * Radius*Radius
    return result

def main():
    ans = Area(10.5, 3.14)
    print(ans)

    ans = Area(Pi=3.14,Radius=10.5)
    print(ans)

if __name__ == "__main__":
    main()
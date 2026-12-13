Age = int(input("Enter Your Age: "))

if((Age>=0) and (Age<=10)):
    print("Free")
elif((Age>=11)and(Age<=40)):
    print("1000")
elif((Age>=41) and(Age<=65)):
    print("700")
else:
    print("500")

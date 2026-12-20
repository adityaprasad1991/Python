def display(name,marks,age):# he paramiter data type is genrice paramiter
    print("Students Name :", name)
    print("Student Marks: ", marks)
    print("Student Age :", age)

def main():
    display(age=34,name= "Rahul",marks=78.90)# using keyword arguments
   # display(name="Pooja", age = 36, 90.89) -> Not Allowed because of 90.89

if __name__ == "__main__":
    main()
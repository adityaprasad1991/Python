data = list()

number = int(input("How Many Number You Want to Enter :"))
print("Enter", number, "Values :")

for i in range(number):
    no = int(input())
    data.append(no)

print(data)
#List - if Data is modifiable you need to list
data = (10,20,30,40)

print(data)

data.append(50)#AttributeError: 'tuple' object has no attribute 'append'. Did you mean to use a 'list' object?

data[0] = 11 #Error : TypeError: 'tuple' object does not support item assignment
data[1] = 21

print(data)
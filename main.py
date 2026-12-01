import math
import random
data1 = random.randint(1, 10)
data2 = random.random()
data3 = math.floor(data2)
data4 = math.ceil(data2)
DataList = [data1, data2, data3, data4, "Hello, World!"]
StringDataList = ["Hello", "Bye", "Good morning", "Good evening", "Good afternoon"]
IntegerListOne = [1, 2, 3, 4, 5, 6]
IntegerListTwo = [7, 8, 9, 10, 11, 12]
IntegerListOne.extend(IntegerListTwo)
print(IntegerListOne)
variable1 = IntegerListOne + IntegerListTwo
print(variable1)
for i in range(len(DataList)):
    print(list[i])
print(DataList)
print(list[0:2])
for item in DataList:
    print(item)
print(min(IntegerListTwo))
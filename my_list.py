# list application in python
# this code creates an empty list
my_list=[]
# the following list of code appends numbers to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# this code inserts a number at index 1
my_list.insert(1,15)
# this list of code appends more numbers to the list
my_list.append(50)
my_list.append(60)
my_list.append(70)
# this prints the current state of the list
print(my_list)
# this removes the item at index 7
my_list.pop(7)
# this prints the list after removing the item
print(my_list)
# this code sorts the list in assending order
my_list.sort()
#this prints the sorted list
print(my_list)
# this code finds the index of the number 30 in the list
index_of_30 = my_list.index(30)
# this prints the index of the number 30
print("Index of 30:", index_of_30)
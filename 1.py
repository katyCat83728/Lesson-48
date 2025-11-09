list = ['Fejoa','Lychee','Mangosteen','WaterMelon','Fiji']
print("The length of the list it ",len(list))
print("The first fruit from my list is" , list[0])
print("The last fruit from my list is" , list[-1])

list.append("Mango")
print(list)

list.remove("Lychee")
print(list)

list.pop(2)
print(list)

list.sort()
print(list)

list.reverse()
print(list)

print("multiplication on a list" ,list*2)

print(list[1:3])
list.clear()
print(list)
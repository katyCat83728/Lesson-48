def test(lst):
    result = {}
    for i in lst:
        result[i[0]] = i[1: ]
    return result

students = [[1,"Janel",8],[2,"Inara",8],[3,"Zahra",8],[4,"Agdes",8],[5,"Sumaya",8]]

print("\n Original list")
print(students)
print("\n Converted list")
print(test(students))
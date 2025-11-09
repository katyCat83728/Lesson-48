d = {}
d = {1:"Apple",2:"Orange"}
print(d)

d = {1:"Apple",2:"Orange","age":5,"subjects":["Science","English"]}
print(d[1])
print(d.get(8,'notfound'))

d["age"] = 91
d["fruit"] = "paraguay"
print(d)

d.pop("subjects")
print(d)

d.clear()
print(d)
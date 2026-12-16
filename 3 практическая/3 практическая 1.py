#Константы переменных
a = 42
b = 3.14159
c = "Hello, Python!"
d = True
e = [1, 2, 3]
f = (4, 5, 6)
g = {"name": "Alice", "age": 30}
h = {7, 8, 9}
i = None

#Вывод каждой переменной
variables = {"a": a, "b": b, "c": c, "d": d, "e": e, "f": f, "g": g, "h": h, "i": i}

for name, value in variables.items():
    print(f"Переменная {name} ({value!r}): {type(value)}")
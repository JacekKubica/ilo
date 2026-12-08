
def make_hello_string(name):
    #return print("Hello " + name)
    return f"Hello {name}"

def print_hello(name):
    print(make_hello_string(name))

def suma(l):
    s = 0
    for x in l:
        s += x
    return s

def srednia_arytmetyczna(l):
    return suma(l) / len(l)

print_hello("Jacek")
l = [1, 2, 3]
s = suma(l)
avg = srednia_arytmetyczna(l)
print(s, avg)
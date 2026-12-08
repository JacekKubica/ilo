

def add_one(x):
    x = x + 1
    return x

y = 1
x = add_one(y)
print(x, y)

def append_a(s):
    s += "a"
    return s

s = "Hello"
s2 = append_a(s)
print(s, s2)


def double_first_element(l):
    l[0] *= 2

l = [1, 2, 3]
double_first_element(l)
print(l)


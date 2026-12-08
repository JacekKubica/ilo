
def eval_f(f, x):
    return f(x)

def sq(x):
    return x * x

def cube(x):
    return x * x * x

def apply_to_all(l, f):
    for i in range(len(l)):
        l[i] = f(l[i])

print(eval_f(sq, 10))
print(eval_f(cube, 10))

l = [1, 2, 3, 4, 5]
apply_to_all(l, sq)
print(l)
apply_to_all(l, cube)
print(l)
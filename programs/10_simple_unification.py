
def unify(x, y):
    if x == y:
        return {}

    if x.islower():
        return {x: y}

    if y.islower():
        return {y: x}

    return None


x = "john"
y = "mary"

result = unify(x, y)

print("Expression 1:", x)
print("Expression 2:", y)

if result is not None:
    print("Unification Successful!")
    print("Substitution:", result)
else:
    print("Unification Failed!")

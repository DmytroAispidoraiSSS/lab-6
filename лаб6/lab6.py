from safe_division import safe_division

@safe_division
def add(a, b):
    return a / b

print(add(0, 9))   
print(add(5, 0))   
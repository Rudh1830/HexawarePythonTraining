import dis
def add(a,b):
    return a + b
dis.dis(add)
print(add(2,3))
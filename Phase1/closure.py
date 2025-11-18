def outer(x):
    print(f"Inside outer function {x}")
    def inner(y):
        nonlocal x
        x=x+10
        print(f"inside Inner function {x} {y}")
        return x + y
    return inner

print("result of inner",outer(5)(10))

result=outer(20)
print("result of inner",result(30))
print("result of inner",result(30))
print("result of inner",result(30))


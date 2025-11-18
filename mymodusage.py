import mymod
from mymod import lengthandCase, stringreetUpper


print(mymod.add(10, 5))
print(mymod.multiply(10, 5))

seta={1,45,15,78,3,600}
setb={78,3,600,900,1000}
mymod.print_list_info(list(seta))
mymod.set_operations(seta,setb)

#lengthandCase("HelloWorld")
print(lengthandCase("HelloWorld"))
print(stringreetUpper("alice"))
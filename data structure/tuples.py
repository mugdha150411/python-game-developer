address=(215,"burj khalifa","b block","mankhool","dubai","UAE")
print(address)
print(type(address))
print(address[-3])
for i in address:
    print(i)
#unpacking
t=(1,2,3)
n1,n2,n3=t
print(n1)
print(n2)
print(n3)
#tuple with 1 item
fruit=tuple("mango")
print(type(fruit))
#tuple without brackets
tup=4,7,3
print(type(tup))
tup.pop(2)
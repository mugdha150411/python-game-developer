temp=(34,27,40,20,25,27,25,32,16,29)
count=0
print(temp[1:5])
print(min(temp))
print(max(temp))
for i in temp:
    if i>30:
        count+=1
print(count)
l=list(temp)
print(l)
l.append(35)
print(l)
nums=input()
t=int(input())
c=0
for i in nums:
    if i.isdigit() and int(i)**2==t:
        c+=1
print(c)
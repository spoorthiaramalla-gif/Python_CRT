nums=input()
s=0

for i in nums:
    if i.isdigit():
        s +=int(i) ** 2

print(s)
    
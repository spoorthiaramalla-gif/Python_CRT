nums=input().split(",")
s=0
for i in nums:
    x=(int(i)*int(i))
    s+=x
    print("square",x)
print("sum",s)
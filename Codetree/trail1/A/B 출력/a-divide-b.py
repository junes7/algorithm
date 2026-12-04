import math
a,b=map(int,input().split())
rlt=""
for i in range(21):
    if i==1:
        rlt+="."
    c=a//b
    d=a%b
    a=d*10
    rlt+=str(c)
print(rlt)
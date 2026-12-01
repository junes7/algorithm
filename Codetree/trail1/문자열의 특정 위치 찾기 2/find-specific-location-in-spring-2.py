arr=['apple','banana','grape','blueberry','orange']
ch,cnt=input(),0
for c in arr:
    if len(c)>3 and (c[2]==ch or c[3]==ch):
        print(c)
        cnt+=1
print(cnt)
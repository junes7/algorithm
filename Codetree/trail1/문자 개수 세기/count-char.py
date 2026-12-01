txt=input()
ch=input()
cnt=0
for i in range(len(txt)):
    if txt[i]==ch:
        cnt+=1
print(cnt)
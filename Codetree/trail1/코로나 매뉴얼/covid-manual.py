rlt,cnt='',0
for _ in range(3):
    sym,temp=input().split()
    temp=int(temp)
    if temp>=37:
        rlt='A' if sym=='Y' else 'B'
    else:
        rlt='C' if sym=='Y' else 'D'
    if rlt=='A':
        cnt+=1
print('E' if cnt>=2 else 'N')
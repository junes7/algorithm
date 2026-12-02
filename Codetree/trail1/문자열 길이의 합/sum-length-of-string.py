n=int(input())
arr=[input() for _ in range(n)]
tot,cnt=0,0
for i in range(n):
    if arr[i][0]=='a':
        cnt+=1
    tot+=len(arr[i])
print(tot,cnt)
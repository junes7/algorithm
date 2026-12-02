n=int(input())
arr=[input() for _ in range(n)]
ch=input()
tot,cnt=0,0
for i in range(n):
    if arr[i][0]==ch:
        cnt+=1
        tot+=len(arr[i])
print(cnt,f"{tot/cnt:.2f}")
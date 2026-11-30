n=int(input())
arr=[[0 for _ in range(n)] for _ in range(n)]
for j in range(n):
    arr[j][0]=arr[0][j]=1
for i in range(1,n):
    for j in range(1,n):
        arr[i][j]=arr[i-1][j]+arr[i][j-1]+arr[i-1][j-1]
for elem in arr:
    for c in elem:
        print(c,end=' ')
    print()
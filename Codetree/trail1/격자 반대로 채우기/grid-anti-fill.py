n,num=int(input()),1
arr=[[0 for _ in range(n)] for _ in range(n)]
for j in range(n):
    if j%2==0:
        for i in range(n-1,-1,-1):
            arr[i][n-1-j]=num
            num+=1
    else:
        for i in range(n):
            arr[i][n-1-j]=num
            num+=1
for elem in arr:
    for c in elem:
        print(c,end=' ')
    print()
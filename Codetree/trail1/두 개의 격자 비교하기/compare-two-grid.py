n,m=map(int,input().split())
arr1=[[*map(int,input().split())] for _ in range(n)]
arr2=[[*map(int,input().split())] for _ in range(n)]
rlt=[[0 if arr1[i][j]==arr2[i][j] else 1 for j in range(m)] for i in range(n)]
for elem in rlt:
    for c in elem:
        print(c,end=' ')
    print()
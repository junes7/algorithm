n,m=map(int,input().split())
arr=[[m*i+j for j in range(1,m+1)] for i in range(n)]
for elem in arr:
    for c in elem:
        print(c,end=' ')
    print()
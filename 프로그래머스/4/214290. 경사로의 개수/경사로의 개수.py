dy,dx = [1,-1,0,0],[0,0,1,-1]
mod = 10**9+7
def multiply(A,B):
    rlt = [[0]*L for i in range(L)]
    for y in range(L):
        for x in range(L):
            for i in range(L):
                rlt[y][x] += A[y][i]*B[i][x]
            rlt[y][x] %= mod
    return rlt
def cal(A,N):
    if N==1:
        return A
    C1 = cal(A,N//2); C2 = multiply(C1,C1)
    return multiply(C2,A) if N%2 else C2       
def solution(grid, D, k):
    global N,M,L
    N,M = len(grid),len(grid[0]); L = N*M
    DP = [[[int(i==j) for i in range(L)] for j in range(L)]]+[[[0]*L for i in range(L)] for i in range(len(D))]
    for d in range(len(D)):
        for y in range(N):
            for x in range(M):
                for i in range(4):
                    y1,x1 = y+dy[i],x+dx[i]
                    if 0<=y1<N and 0<=x1<M and grid[y1][x1]-grid[y][x]==D[d]:
                        for l in range(L):
                            DP[d+1][l][y1*M+x1] += DP[d][l][y*M+x]
    return sum(map(sum,cal(DP[-1],k)))%mod
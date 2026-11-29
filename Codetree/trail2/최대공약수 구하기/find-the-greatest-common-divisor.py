n,m = tuple(map(int, input().split()))
def gcd(n,m):
    for i in range(min(n,m),0,-1):
        if n%i==0 and m%i==0:
            return i
print(gcd(n,m))
def solution(n):
    dp = [1, 1, 2, 5] + [0] * n
    for i in range(3, n+1):
        v = 0
        for j in range(i):
            v += dp[j]*dp[i-j-1]
        dp[i] = v
    return dp[n]
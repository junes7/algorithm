def solution(cookie):
    rlt = 0
    for i in range(len(cookie)-1):
        l, r = i, i+1
        l_sum, r_sum = cookie[i], cookie[i+1]
        while True:
            if l_sum == r_sum and l_sum > rlt:
                rlt = l_sum
            if l > 0 and l_sum <= r_sum:
                l -= 1
                l_sum += cookie[l]
            elif r < len(cookie)-1 and l_sum >= r_sum:
                r += 1
                r_sum += cookie[r]
            else:
                break
    return rlt
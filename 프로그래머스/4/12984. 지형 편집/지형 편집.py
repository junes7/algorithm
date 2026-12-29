def solution(land, P, Q):
    lst = []
    for i in land:
        lst += i
    lst = sorted(lst)
    n = len(lst)
    rlt = sum(lst)*Q
    cost = (sum(lst) - lst[0]*n )*Q  
    rlt = min(rlt, cost)
    for i in range(1, n):
        if lst[i] != lst[i-1]:
            cost += (P * i * (lst[i]-lst[i-1])) - (Q * (n-i) * (lst[i]-lst[i-1]))
            rlt = min(rlt, cost)          
    return rlt
def solution(distance, rocks, n):
    rlt = 0
    rocks.append(distance)
    rocks.sort()
    st,end = 1,distance 
    while st <= end:
        mid = (st + end) // 2 
        prev,cnt = 0,0
        for rock in rocks:
            if rock - prev < mid:
                cnt += 1
                if cnt > n: break 
            else:
                prev = rock     
        if cnt > n:
            end = mid - 1 
        else:
            rlt = mid 
            st = mid + 1
    return rlt
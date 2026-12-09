import heapq
def solution(food_times, k):
    rlt = -1
    h = []
    for i in range(len(food_times)):
        heapq.heappush(h, (food_times[i], i + 1))
    fnum = len(food_times)  # 남은 음식 개수
    prev = 0  # 이전에 제거한 음식의 food_time
    while h:
        # 먹는데 걸리는 시간: (남은 양) * (남은 음식 개수)
        t = (h[0][0] - prev) * fnum
        # 시간이 남을 경우 현재 음식 빼기
        if k >= t:
            k -= t
            prev, _ = heapq.heappop(h)
            fnum -= 1
        # 시간이 부족할 경우(음식을 다 못먹을 경우) 남은 음식 중에 먹어야 할 음식 찾기
        else:
            idx = k % fnum
            h.sort(key=lambda x: x[1])
            rlt = h[idx][1]
            break
    return rlt
from collections import deque
def solution(n, path, order):
    graph = [[] for _ in range(n)]
    for a, b in path:
        graph[a].append(b)
        graph[b].append(a)
    prerequisite = [-1] * n
    for before, after in order:
        prerequisite[after] = before
    # 유일한 입구에 선행 조건이 있으면 탐험을 시작할 수 없다.
    if prerequisite[0] != -1:
        return False
    waiting = [-1] * n
    visited = [False] * n
    queue = deque([0])
    visited_count = 0
    while queue:
        room = queue.popleft()
        if visited[room]:
            continue
        before = prerequisite[room]
        if before != -1 and not visited[before]:
            # 이 방은 아직 통과할 수 없으므로 이웃 탐색도 보류한다.
            waiting[before] = room
            continue
        visited[room] = True
        visited_count += 1
        # 현재 방을 방문하면서 선행 조건이 충족된 방을 다시 확인한다.
        if waiting[room] != -1:
            queue.append(waiting[room])
            waiting[room] = -1
        for next_room in graph[room]:
            if not visited[next_room]:
                queue.append(next_room)
    return visited_count == n
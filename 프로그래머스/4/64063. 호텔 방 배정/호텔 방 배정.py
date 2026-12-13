import sys
sys.setrecursionlimit(10000000) # 설정해주지 않으면 재귀가 많이 일어나면서 런타임에러 등이 나타날 수 있다.
def findEmptyRoom(num, rooms): # 빈방을 찾는 함수
    if num not in rooms:        
        rooms[num] = num + 1
        return num
    empty = findEmptyRoom(rooms[num], rooms)
    rooms[num] = empty + 1
    return empty
def solution(k, room_num):
    rlt = []
    rooms = dict() # 몇번 방이 비어있는지 체크하는 딕셔너리
    for num in room_num:
        emptyRoom = findEmptyRoom(num, rooms)
        rlt.append(emptyRoom)
    return rlt
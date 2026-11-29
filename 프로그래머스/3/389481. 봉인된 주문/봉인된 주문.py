def num_to_spell(n): # 숫자를 문자열(주문)로 변환
    spell = ""
    while n > 0:
        n = n-1
        remainder = n % 26
        spell += chr(97 + remainder)
        n = n // 26
    return spell[::-1]

def spell_to_num(spell:str): # 문자열(주문)을 숫자로 변환
    rlt = 0
    for i, char in enumerate(spell[::-1]):
        rlt += (ord(char) - 97 + 1)*(26**i)
    return rlt

def solution(n, bans):
    # 제외할 주문을 숫자료 변환하고 정렬
    bans = [spell_to_num(ban) for ban in bans]
    bans.sort()
    # 제외할 숫자 개수 탐색 (upper)
    prev = 0
    cur_n = n
    while prev != cur_n: # 제외할 개수는 동적으로 움직여야 하므로
        prev = cur_n
        left, right = 0, len(bans)
        while left < right: # 이진탐색
            mid = (left + right) // 2
            if bans[mid] <= cur_n:
                left = mid + 1
            else:
                right = mid
        cur_n = n + left
    return num_to_spell(cur_n)
n=int(input())
arr=input().split()
txt=''.join(arr)
cnt=len(txt)//5
for i in range(cnt+1):
    print(txt[5*i:5*i+5])
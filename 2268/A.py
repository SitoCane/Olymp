t = int(input())
while t:
    n, k = map(int, input().split(' '))
    arr = list(map(int, input().split()))
    score = 0
    while len(arr) >= k:
        score += arr[k-1] if arr[k-1]>=arr[len(arr)-k] else arr[len(arr)-k]
        arr.pop(k-1) if arr[k-1]>=arr[len(arr)-k] else arr.pop(len(arr)-k)
    print(score)
    t-=1
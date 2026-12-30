t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    score = 0
    while len(arr) >= k:
        i = k-1 if arr[k-1] >= arr[-k] else len(arr)-k
        score += arr[i]; arr.pop(i)
    print(score)

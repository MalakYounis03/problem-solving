k, w, n = map(int, input().split())
count = k * n * (n+1) // 2
ans = max(0, count - w)
print(ans)
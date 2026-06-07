n = int(input())
arr = list(map(int, input().split()))
missing = n - len([x for x in arr if x <= n])
print(missing)
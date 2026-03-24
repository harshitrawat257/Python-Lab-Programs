n = int(input())
nums = list(map(int, input().split()))
t = tuple(nums[:n])

print(len(t))
print(t[-1])
print(t[::-1])
print("Yes" if 5 in t else "No")

t2 = t[1:-1]
t2 = tuple(sorted(t2))
print(t2)
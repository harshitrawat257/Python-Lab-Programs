n = int(input())
prices = tuple(map(int, input().split()))

print(len(prices))
print(min(prices))
print(max(prices))
print(tuple(sorted(prices)))
print(prices.count(max(prices)))
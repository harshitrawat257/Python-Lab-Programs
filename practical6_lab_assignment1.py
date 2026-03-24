s = input()

vowels = "aeiouAEIOU"
v = 0
c = 0
spaces = 0
lower = 0

for ch in s:
    if ch in vowels:
        v += 1
    if ch.isalpha() and ch not in vowels:
        c += 1
    if ch == " ":
        spaces += 1
    if ch.islower():
        lower += 1

print(v)
print(c)
print(spaces)
print(lower)
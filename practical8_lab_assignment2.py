src = input()
dst = input()

with open(src, "r") as f:
    lines = f.readlines()

filtered = []
for line in lines:
    s = line.strip()
    if s.startswith("#") or s == "":
        continue
    if "#" in line:
        line = line[:line.index("#")]
    filtered.append(line.rstrip() + "\n")

with open(dst, "w") as f:
    f.writelines(filtered)

print("Source File Content:")
with open(src, "r") as f:
    print(f.read())

print("Destination File Content:")
with open(dst, "r") as f:
    print(f.read())
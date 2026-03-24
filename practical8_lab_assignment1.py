source = input()
destination = input()

with open(source, "r") as f:
    data = f.read()

with open(destination, "w") as f:
    f.write(data.upper())
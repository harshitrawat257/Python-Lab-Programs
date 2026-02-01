


voltage = float(input("Enter the voltage (V): "))
resistance = float(input("Enter the resistance (R): "))


current = voltage / resistance


print(f"Current (I) = {current:.2f} A")


if current < 0.5:
    print("Low current")
elif 0.5 <= current <= 2:
    print("Normal current")
else:
    print("High current")

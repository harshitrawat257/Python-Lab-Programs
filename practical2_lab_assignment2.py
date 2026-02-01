
hardness = float(input("Enter hardness of steel: "))
carbon = float(input("Enter carbon content of steel: "))
tensile = float(input("Enter tensile strength of steel: "))


condition1 = hardness > 50
condition2 = carbon < 0.7
condition3 = tensile > 5600


if condition1 and condition2 and condition3:
    grade = 10
elif condition1 and condition2:
    grade = 9
elif condition2 and condition3:
    grade = 8
elif condition1 and condition3:
    grade = 7
elif condition1 or condition2 or condition3:
    grade = 6
else:
    grade = 5


print("Grade of the steel is:", grade)

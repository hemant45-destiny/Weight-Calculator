



weight = (float(input(" Enter Your weight: " )))
unit = input("kg or lbs: ")

if unit == "kg":
    weight = weight * 2.205
    unit = "lbs"
    print(f"Your weight is {weight} {unit}.")
elif unit == "lbs":
    weight = weight / 2.205
    unit = "kg"
    print(f"Your weight is {weight} {unit}.")
else:
   print(f"{unit} is not valid.")


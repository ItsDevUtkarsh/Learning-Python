import math

h = float(input("Enter Height Measure Of Triangle : "))
b = float(input("Enter Base Measure Of Triangle : "))

hyp = math.sqrt(pow(h , 2) + (pow(b , 2)))

print(f"The Hypotenuse Is {hyp}")

print(f"The Hypotenuse Is {round(hyp , 2)}")

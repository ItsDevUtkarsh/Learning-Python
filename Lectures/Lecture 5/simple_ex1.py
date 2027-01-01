#if = do some code only If condition is true else do something else 

age = int(input("Enter Your Age : "))

if age >= 100:
	print("You Are Too Old Signed In . ..")
elif age >= 18:
	print("You Are Signed Up : ")
elif age <= 0:
	print("You Are Not Born Yet ..")
else:
	print("You Are Not 18+ ")


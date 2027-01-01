print("This Program Is A Simple Cart Program")

item = input("What Would You LIke To Buy : ")
price = float(input(f"Whats The Prize Of {item} You Are Buying : "))
quantity = int(input(f"How Many {item} You Want To Buy : "))
total = price * quantity

print("Thanks For Coming To Our Shop")
print("Your Bill Is Ready")

print(f"You Brought {quantity} - {item} for ${total}")
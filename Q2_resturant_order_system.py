print("Welcome! Here's our menu:")
print("1. Pizza - $15.99")
print("2. Burger - $12.50")
print("3. Salad - $9.99")
print("4. Pasta - $13.75")

# Get food choice
choice = int(input("Choose your food (1-4): "))

# Set food price
if choice == 1:
    food = "Pizza"
    price = 15.99
elif choice == 2:
    food = "Burger"
    price = 12.50
elif choice == 3:
    food = "Salad"
    price = 9.99
elif choice == 4:
    food = "Pasta"
    price = 13.75
else:
    print("Invalid choice.")
    exit()

# Ask about drink
drink = input("Do you want a drink for $2.50? (yes/no): ").lower()
drink_price = 2.50 if drink == "yes" else 0.00

# Calculate total
subtotal = price + drink_price
tax = subtotal * 0.08
total = subtotal + tax

# Show bill
print("\n--- Your Order ---")
print(f"{food}: ${price:.2f}")
if drink_price > 0:
    print(f"Drink: ${drink_price:.2f}")
print(f"Tax (8%): ${tax:.2f}")
print(f"Total: ${total:.2f}")
print("Thanks for your order! 🍽️")
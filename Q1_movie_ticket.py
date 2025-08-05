name = input("Enter your name: ")
age = int(input("Enter your age: "))
num_tickets = int(input("How many tickets would you like to purchase? "))

# Determine ticket price based on age
if age < 13:
    ticket_price = 8
    category = "Child"
elif age < 65:
    ticket_price = 12
    category = "Adult"
else:
    ticket_price = 9
    category = "Senior"

# Calculate total cost
total_cost = ticket_price * num_tickets

# Print receipt
print("\n===Movie Ticket Receipt===")
print("-" * 30)
print(f"Name: {name}")
print(f"Age: {age} ({category})")
print(f"Tickets: {num_tickets}")
print(f"Price per ticket: ${ticket_price:.2f}")
print(f"Total cost: ${total_cost:.2f}")
print("-" * 30)
print("Thanks and Enjoy your movie! 🍿")

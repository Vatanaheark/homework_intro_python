print("🐾 Pet Age Converter 🐾")

# Get pet type and age
pet = input("Enter pet type (dog/cat/bird/hamster): ").lower()
age = float(input("Enter your pet's age in human years: "))

# Convert age
if pet == "dog" or pet == "cat":
    if age <= 2:
        pet_age = age * 12
    else:
        pet_age = 24 + (age - 2) * 4
elif pet == "bird":
    pet_age = age * 9
elif pet == "hamster":
    pet_age = age * 25
else:
    pet_age = None

# Display result
print("\n=== PET AGE CONVERSION ===")
if pet_age is not None:
    print(f"Pet Type: {pet.capitalize()}")
    print(f"Human Age: {age} years")
    print(f"Pet Age: {pet_age:.0f} pet years")
    print(f"\nFun Fact: Your {pet} is like a {int(pet_age)}-year-old human!")
else:
    print("Sorry, that pet type isn't supported.")
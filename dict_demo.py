# Creating a dictionary
contact = {
    "name": "Richmond Kay",
    "phone": "0535015684",
    "location": "Sowodadzim"
}
# Accessing a value by its key
print(f"Name: {contact['name']}")
print(f"Phone: {contact['phone']}")
print(f"Location: {contact['location']}")
# Adding a new key-value pair
contact["email"] = "kwamerichmond75@gmail.com"
print(f"Email: {contact['email']}")
# Changing a value
contact["phone"] = "0202491772"
print(f"Updated phone: {contact['phone']}")
# Checking if a key exists
if "email" in contact:
    print("This contact has an email.")
# Looping through all keys and values
print()
print("Full contact details:")
for key, value in contact.items():
    print(f" {key}: {value}")    
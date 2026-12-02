import json


def loaded_contacts():
    try:
        with open("my_contacts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(" Could not read my_contacts.json. Starting with an empty contact book.")
        return []


def save_contacts(contacts):
    with open("my_contacts.json", "w") as file:
        json.dump(contacts, file, indent=2)


def add_contact(contacts):
    print()
    name = input("Name: ")
    phone = input("Phone number: ")
    location = input("Location: ")
    contact = {
        "name": name,
        "phone": phone,
        "location": location
    }
    contacts.append(contact)
    save_contacts(contacts)
    print(f" Added {name}.")


def search_contacts(contacts):
    print()
    search_term = input("search for: ")
    found = []
    search_lower = search_term.lower()
    for contact in contacts:
        if search_lower in contact["name"].lower():
            found.append(contact)
    if len(found) == 0:
        print(f" No contacts found matching '{search_term}'.")
    else:
        print(f" Found {len(found)} contact(s):")
        for contact in found:
            print(f"   {contact['name']} - {contact['phone']} ({contact['location']})")


def list_contacts(contacts):
    print()
    if len(contacts) == 0:
        print(" No contacts yet. Add one first.")
    else:
        print(f" All contacts ({len(contacts)}):")
        for i in range(len(contacts)):
            contact = contacts[i]
            print(f"   {i + 1}. {contact['name']} - {contact['phone']} ({contact['location']})")


def main():
    contacts = loaded_contacts()
    print("=== Contact Book ===")
    print(f"Loaded {len(contacts)} contact(s).")
    while True:
        print()
        print("What would you like to do?")
        print(" 1. Add a contact")
        print(" 2. Search for a contact")
        print(" 3. List all contacts")
        print(" 4. Count by location")
        print("5. Delete a contact")
        print(" 6. Edit a contact")
        print(" 7. Quit")
        choice = input("Enter 1, 2, 3, 4, 5, 6, or 7: ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contacts(contacts)
        elif choice == "3":
            list_contacts(contacts)
        elif choice == "4":
            count_by_location(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            edit_contact(contacts)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print(" Please enter 1, 2, 3, 4, 5, 6, or 7.")

def count_by_location(contacts):
    print()
    if len(contacts) == 0:
        print(" No contacts yet.")
        return
    location_counts ={} 
    for contact in contacts:
        location =contact["location"]
        if location in location_counts:
            location_counts[location] = location_counts[location] + 1
        else:
            location_counts[location] = 1
        print(" contacts by location:")
        for location, count in location_counts.items():
            print(f"  {location}: {count}") 
def delete_contact(contacts):
    if not contacts:
        print(" No contacts to delete.")
        return
    list_contacts(contacts)
    try:
        number = int(input("Enter the number of the contact to delete: "))
        index = number - 1
        if 0 <= index < len(contacts):
            removed = contacts.pop(index)
            save_contacts(contacts)
            print(f" Deleted {removed['name']}.")
        else:
            print(" Invalid contact number.")
    except ValueError:
        print(" please enter a valid number.")
def edit_contact(contacts):
    if not contacts:
        print(" No contacts to edit.")
        return
    list_contacts(contacts)
    try:
        number = int(input("Enter the number of the contact to edit: "))
        index = number - 1
        if 0 <= index < len(contacts):
            contact = contacts[index]
            print(f" Editing {contact['name']}.")
            new_name = input(f"Enter new name (current: {contact['name']}): ").strip()
            new_phone = input(f"Enter new phone (current: {contact['phone']}): ").strip()
            new_location = input(f"Enter new location (current: {contact['location']}): ").strip()
            if new_name:
                contact['name'] = new_name
            if new_phone:
                contact['phone'] = new_phone
            if new_location:
                contact['location'] = new_location
            save_contacts(contacts)
            print(f" Updated {contact['name']}.")
        else:
            print(" Invalid contact number.")
    except ValueError:
        print(" please enter a valid number.")
if __name__ == "__main__":
    main()
            
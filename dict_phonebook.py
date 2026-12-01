import difflib
phonebook = {}

def main():
    print("Welcome to the Phonebook!")
    print("Please select an option:")
    print("1. Add a contact")
    print("2. Search for a contact")
    print("3. Delete a contact")
    print("4. Display all contacts")

    while True:
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            search_contact()
        elif choice == '3':
            delete_contact()
        elif choice == '4':
            display_contacts()
        else:
            print("Invalid choice. Please try again.")

def add_contact():
    name = input("Enter contact name: ")
    phone_number = input("Enter phone number: ")
    phonebook[name] = phone_number
    print(f"Contact {name} added successfully!")

def search_contact():
    name = input("Enter contact name to search: ")
    # better search approach with difflib
    close_matches = difflib.get_close_matches(name, phonebook.keys(), n=1, cutoff=0.6)
    if name in phonebook:
        print(f"Contact found: {name} - {phonebook[name]}")
    elif close_matches:
        print(f"Did you mean {close_matches[0]}?")
    else:
        print(f"Contact {name} not found.")

def delete_contact():
    name = input("Enter contact name to delete: ")
    if name in phonebook:
        del phonebook[name]
        print(f"Contact {name} deleted successfully!")
    else:
        print(f"Contact {name} not found.")

def display_contacts():
    if not phonebook:
        print("No contacts found.")
    else:
        print("Contacts:")
        for name, phone_number in phonebook.items():
            print(f"{name} - {phone_number}")

if __name__ == "__main__":
    main()
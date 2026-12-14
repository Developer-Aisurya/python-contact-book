"""Contact Book: a simple command-line phonebook.

Features: add, show, search, update and delete contacts.
Contacts are stored in memory only (they are lost when the program exits).
"""

NUMBER_LENGTH = 10

contacts = {}  # {"Rahul": "9876543210"}


def get_valid_name():
    """Keep asking until the user enters a non-empty name."""
    while True:
        name = input("Please enter the contact name: ").strip().title()
        if name:
            return name
        print("Name cannot be empty.")


def get_valid_number():
    """Keep asking until the user enters a valid 10 digit number."""
    while True:
        number = input("Please enter the contact number: ").strip()
        if number.isdigit() and len(number) == NUMBER_LENGTH:
            return number
        print(f"Please enter a valid {NUMBER_LENGTH} digit number.")


def add_contact():
    name = get_valid_name()
    while name in contacts:
        print("This contact already exists.")
        name = get_valid_name()
    contacts[name] = get_valid_number()
    print("Contact added successfully.")


def show_contacts():
    if not contacts:
        print("There are no contacts!")
        return
    for name, number in contacts.items():
        print(f"Contact Name: {name}\nContact Number: {number}\n")


def search_contact():
    query = input("Please search by name or number: ").strip().title()
    for name, number in contacts.items():
        if query == name or query == number:
            print(f"Contact Name: {name}\nContact Number: {number}")
            break
    else:
        print("Contact not found!")


def delete_contact():
    name = input("Enter the name you want to delete: ").strip().title()
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("Contact doesn't exist.")


def update_contact():
    name = input("Enter the name you want to update: ").strip().title()
    if name in contacts:
        contacts[name] = get_valid_number()
        print("Contact updated successfully.")
    else:
        print("Contact doesn't exist.")


MENU_TEXT = """
===== Contact Book =====
1. Add new contact
2. Show all contacts
3. Search
4. Update contact
5. Delete contact
9. Exit"""

OPTIONS = {
    "1": add_contact,
    "2": show_contacts,
    "3": search_contact,
    "4": update_contact,
    "5": delete_contact,
}


def menu():
    while True:
        print(MENU_TEXT)
        choice = input("Please select an option: ").strip()
        if choice == "9":
            print("Exiting...")
            break
        if choice in OPTIONS:
            OPTIONS[choice]()
        else:
            print("Please enter a valid option!")


if __name__ == "__main__":
    menu()

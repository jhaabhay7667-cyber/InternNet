
def find_contact_name(contacts: dict, name: str):
    for saved_name in contacts:
        if saved_name.lower() == name.lower():
            return saved_name
    return None


def validate_phone(phone: str) -> str:
    phone = phone.strip()

    clean_phone = phone.replace(" ", "").replace("-", "")

    if clean_phone.startswith("+"):
        clean_phone = clean_phone[1:]

    if not clean_phone.isdigit() or not 7 <= len(clean_phone) <= 15:
        raise ValueError("Please enter a valid phone number.")

    return phone


def add_contact(contacts: dict, name: str, phone: str):
    name = name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    if find_contact_name(contacts, name):
        raise ValueError("Contact already exists.")

    phone = validate_phone(phone)
    contacts[name] = phone

    print("Contact added successfully!")


def view_contacts(contacts: dict):
    if not contacts:
        print("No contacts found.")
        return

    print("\n====== All Contacts ======")

    for name, phone in contacts.items():
        print(f"Name: {name} | Phone: {phone}")


def search_contact(contacts: dict, name: str):
    saved_name = find_contact_name(contacts, name)

    if saved_name:
        print(f"Name: {saved_name}")
        print(f"Phone: {contacts[saved_name]}")
        return contacts[saved_name]

    print("Contact not found.")
    return None


def update_contact(contacts: dict, name: str, new_phone: str):
    saved_name = find_contact_name(contacts, name)

    if not saved_name:
        print("Contact not found.")
        return False

    new_phone = validate_phone(new_phone)
    contacts[saved_name] = new_phone

    print("Contact updated successfully!")
    return True


def delete_contact(contacts: dict, name: str):
    saved_name = find_contact_name(contacts, name)

    if not saved_name:
        print("Contact not found.")
        return False

    del contacts[saved_name]

    print("Contact deleted successfully!")
    return True


def main():
    contacts = {}

    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                name = input("Enter name: ")
                phone = input("Enter phone number: ")
                add_contact(contacts, name, phone)

            elif choice == "2":
                view_contacts(contacts)

            elif choice == "3":
                name = input("Enter name to search: ")
                search_contact(contacts, name)

            elif choice == "4":
                name = input("Enter name to update: ")
                phone = input("Enter new phone number: ")
                update_contact(contacts, name, phone)

            elif choice == "5":
                name = input("Enter name to delete: ")
                delete_contact(contacts, name)

            elif choice == "6":
                print("Thank you for using Contact Book!")
                break

            else:
                print("Invalid choice! Please select 1 to 6.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()

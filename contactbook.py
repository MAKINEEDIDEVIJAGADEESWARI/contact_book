contact = {}
def add_contacts(n):

    for i in range(n):
        name = input().lower().strip()

        while name in contact or name == "":
            if name in contact:
                print("THAT NAME ALREADY EXISTS!!")

            else:
                print("ENTERED EMPTY SPACE ---> NAME!!")

            name = input().lower().strip()
        phone_number = input().strip()

        while phone_number == "":

            print("ENTERED EMPTY SPACE ---> PHONE_NUMBER!!")
            phone_number = input().strip()
        contact[name] = phone_number

    return contact
def show_all():

    if not contact:
        print("NO CONTACTS YET!!")

    else:
        for name,phone_number in contact.items():
            print(f"{name}: {phone_number}")


def search_contact(name):
    name = name.lower().strip()

    if name in contact:
        print(f"{name}: {contact[name]}")

    else:
        print("CONTACTS NOT FOUND!!")

def delete_contact(name):
    name = name.lower().strip()
    if name in contact:
        del contact[name]
        print(f"{name} has been deleted from contacts.")

    else:
        print("ENTERED CONTACT NAME NOT FOUND!!")

while True:
    print("1.Add 2.Showall 3.Search 4.Delete 5.Exit")
    choice = input("Enter your choice:").lower().strip()

    if choice == "1":
        n = input("How many contacts to add?")
        if n.isdigit():
            n = int(n)
        else:
            print("Invalid input. Please enter a valid number.")
            continue
        add_contacts(n)
    elif choice == "2":
        show_all()
    elif choice == "3":
        search = input("Enter element --> search:").lower().strip()
        search_contact(search)
    elif choice == "4":
        delete = input("Enter element --> delete:").lower().strip()
        delete_contact(delete)
    elif choice == "5":
        print("EXIT")
        break
    else:
        print("Invalid choice please enter in above options")

# Performer Management - Author: Kai Quitco
# Music Festival Management System
# ===================================================

import performers_library
import pprint

def save_performers():
    with open("performers_library.py", "w") as file:
        file.write("performers = ")
        file.write(
            pprint.pformat(
                performers_library.performers,
                sort_dicts=False
              )
        )

# -------------------------------------------------------------

def view_performers():
    print("========== PERFORMERS ==========")

    if not performers_library.performers:
        print("No performers have been registered.")
        return

    for performer in performers_library.performers:
        print("---------------------")
        print(f"ID: {performer['id']}")
        print(f"Name: {performer['name']}")
        print(f"Genre: {performer['genre']}")
        print(f"Email: {performer['contact']}")

    print("---------------------")

# -------------------------------------------------------------
#Add Perfomers
# -------------------------------------------------------------

def add_performer():
    print("\n========== ADD PERFORMER ==========")

    name = input("Enter performer name: ").strip()

    if not name:
        print("Error: Performer name cannot be empty.")
        return

    for performer in performers_library.performers:
        if performer["name"].lower() == name.lower():
            print("Error: This performer already exists.")
            return

    genre = input("Enter music genre: ").strip()

    if not genre:
        print("Error: Genre cannot be empty.")
        return

    email = input("Enter contact email: ").strip()

    if "@" not in email or "." not in email:
        print("Error: Please enter a valid email address.")
        return

    if performers_library.performers:
        new_id = max(
            performer["id"]
            for performer in performers_library.performers
        ) + 1
    else:
        new_id = 1

    new_performer = {
        "id": new_id,
        "name": name,
        "genre": genre,
        "email": email
    }

    performers_library.performers.append(new_performer)

    save_performers()

    print(f"\n{name} has been successfully added!")

# -------------------------------------------------------------
# Search Performers
# -------------------------------------------------------------

def search_performer():
    print("\n========== SEARCH PERFORMER ==========")

    name = input("Enter performer name to search: ").strip()

    if not name:
        print("Error: Search cannot be empty.")
        return

    found = False

    for performer in performers_library.performers:
        if name.lower() in performer["name"].lower():
            print("\nPerformer found:")
            print(f"ID: {performer['id']}")
            print(f"Name: {performer['name']}")
            print(f"Genre: {performer['genre']}")
            print(f"Email: {performer['email']}")
            found = True

    if not found:
        print("No matching performer was found.")

# -------------------------------------------------------------
#Update Performers
# -------------------------------------------------------------

def update_performer():
    print("\n========== UPDATE PERFORMER ==========")

    try:
        performer_id = int(input("Enter performer ID to update: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    for performer in performers_library.performers:
        if performer["id"] == performer_id:

            print("\nCurrent performer details:")
            print(f"Name: {performer['name']}")
            print(f"Genre: {performer['genre']}")
            print(f"Email: {performer['email']}")

            print("\nEnter new details (leave blank to keep current details).")

            new_name = input("New name: ").strip()
            new_genre = input("New genre: ").strip()
            new_email = input("New email: ").strip()

            if new_name:
                for other in performers_library.performers:
                    if (
                        other["id"] != performer_id
                        and other["name"].lower() == new_name.lower()
                    ):
                        print("Error: Another performer already has that name.")
                        return

            if new_email:
                if "@" not in new_email or "." not in new_email:
                    print("Error: Please enter a valid email address.")
                    return

            if new_name:
                performer["name"] = new_name

            if new_genre:
                performer["genre"] = new_genre

            if new_email:
                performer["email"] = new_email

            save_performers()

            print("\nPerformer successfully updated!")
            return

    print("Error: Performer ID not found.")

# -------------------------------------------------------------
#Remove Performer
# -------------------------------------------------------------

def delete_performer():
    print("\n========== DELETE PERFORMER ==========")

    try:
        performer_id = int(input("Enter performer ID to delete: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    for performer in performers_library.performers:
        if performer["id"] == performer_id:

            print("\nPerformer selected:")
            print(f"Name: {performer['name']}")
            print(f"Genre: {performer['genre']}")

            confirmation = input(
                "Are you sure you want to delete this performer? (y/n): "
            ).strip().lower()

            if confirmation == "y":
                performers_library.performers.remove(performer)
                save_performers()
                print("Performer successfully deleted!")
            else:
                print("Deletion cancelled.")

            return

    print("Error: Performer ID not found.")

# -------------------------------------------------------------
# Menu
# -------------------------------------------------------------

def performer_menu():
    while True:
        print("\n===================================")
        print("       PERFORMER MANAGEMENT")
        print("===================================")
        print("1. Add Performer")
        print("2. View All Performers")
        print("3. Search Performer")
        print("4. Update Performer")
        print("5. Delete Performer")
        print("6. Exit")
        print("===================================")

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            add_performer()

        elif choice == "2":
            view_performers()

        elif choice == "3":
            search_performer()

        elif choice == "4":
            update_performer()

        elif choice == "5":
            delete_performer()

        elif choice == "6":
            print("\nExiting Performer Management. Goodbye!")
            break

        else:
            print("\nInvalid option. Please select a number between 1 and 6.")

if __name__ == "__main__":
    performer_menu()

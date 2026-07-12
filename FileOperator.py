import os
from datetime import datetime


class JournalManager:

    def __init__(self):
        self.file_name = "journal.txt"

    # Add entry
    def add_entry(self):

        entry = input("\nEnter your journal entry: ")

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        with open(self.file_name, "a") as file:

            file.write(f"\n[{current_time}]\n")
            file.write(entry + "\n")

        print("Entry added successfully!")

    # View entries
    def view_entries(self):

        try:

            with open(self.file_name, "r") as file:

                data = file.read()

                if data.strip() == "":
                    print("\nNo journal entries found.")
                else:
                    print("\n----- Journal Entries -----")
                    print(data)

        except FileNotFoundError:

            print("\nError: Journal file does not exist.")

    # Search entry
    def search_entry(self):

        keyword = input("\nEnter keyword or date to search: ")

        try:

            with open(self.file_name, "r") as file:

                lines = file.readlines()

                found = False

                print("\nMatching Entries:\n")

                for line in lines:

                    if keyword.lower() in line.lower():

                        print(line.strip())
                        found = True

                if not found:

                    print("No matching entry found.")

        except FileNotFoundError:

            print("\nError: Journal file does not exist.")

    # Delete all entries
    def delete_entries(self):

        try:

            choice = input(
                "\nAre you sure you want to delete all entries? (yes/no): "
            )

            if choice.lower() == "yes":

                os.remove(self.file_name)

                print("All journal entries deleted.")

            else:

                print("Deletion cancelled.")

        except FileNotFoundError:

            print("No journal entries to delete.")

        except PermissionError:

            print("Permission denied.")

    # Menu
    def menu(self):

        while True:

            print("\n===== Personal Journal Manager =====")

            print("1. Add New Entry")
            print("2. View All Entries")
            print("3. Search Entry")
            print("4. Delete All Entries")
            print("5. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":

                self.add_entry()

            elif choice == "2":

                self.view_entries()

            elif choice == "3":

                self.search_entry()

            elif choice == "4":

                self.delete_entries()

            elif choice == "5":

                print("\nThank you for using Journal Manager.")
                break

            else:

                print("\nInvalid option. Please try again.")


# Object creation

journal = JournalManager()

journal.menu()
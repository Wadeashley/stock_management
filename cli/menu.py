"""
Main Menu

Provides the command-line interface of the application.
It allows users to navigate between product, category,
and stock management features.
"""


class Menu:

    @staticmethod
    def display():
        while True:
            print("\n========== STOCK MANAGEMENT ==========")
            print("1. Product Management")
            print("2. Category Management")
            print("3. Stock Management")
            print("0. Exit")

            choice = input("\nChoose an option: ")
            if choice == "1":
                print("Opening Product Menu...")

            elif choice == "2":
                print("Opening Category Menu...")

            elif choice == "3":
                print("Opening Stock Menu...")

            elif choice == "0":

                print("Application closed.")
                break
            else:
                print("Invalid option.")

# -------------------------------
# Expense Tracker Project
# -------------------------------

# Lists to store expense details
categories = []
amounts = []

while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Display Total Spending")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        category = input("Enter Expense Category: ")
        amount = float(input("Enter Expense Amount: "))

        categories.append(category)
        amounts.append(amount)

        print("Expense Added Successfully!")

    elif choice == "2":
        if len(categories) == 0:
            print("\nNo expenses added yet.")
        else:
            print("\n----- Expense List -----")
            for i in range(len(categories)):
                print(f"{i+1}. {categories[i]} - ₹{amounts[i]:.2f}")

    elif choice == "3":
        total = sum(amounts)
        print("\nTotal Spending = ₹", total)

    elif choice == "4":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("Invalid Choice! Please try again.")
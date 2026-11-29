# Expense Tracker Project
expenses = []  # list of expenses in form of dictionary

print("Welcome to Expense tracker :")

while True:
    print("\n===MENU===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")
    
    choice = int(input("Please Enter Your Choice: "))

    # ADD EXPENSE
    if choice == 1:
        date = input("kis date par kharcha kiya tha? ")
        category = input("kis type ka kharcha kiya? [food, travel, shopping, others]: ")
        description = input("Aur detail dedo: ")
        amount = float(input("Enter the amount: "))
        
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)  # Fixed variable name
        print("\nDone bro. Expense is added successfully")

    # VIEW ALL EXPENSES
    elif choice == 2:  # Changed from 'if' to 'elif'
        if len(expenses) == 0:
            print("No Expenses Added. jao pehlai kharcha kro.")
        else:
            print("====yai hai aapka sara Expense====")
            count = 1
            for eachkharcha in expenses:
                print(f"Kharcha Number {count} -> {eachkharcha['date']}, {eachkharcha['category']}, {eachkharcha['description']}, {eachkharcha['amount']}")
                count += 1  # Increments the counter

    # VIEW TOTAL SPENDING
    elif choice == 3:
        total = 0
        for eachkharcha in expenses:
            total = total + eachkharcha["amount"]
        print("\nTOTAL KHARCHA = ", total)

    # EXIT
    elif choice == 4:
        print("Dhanyawad app nai hamara system use KIYA")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")

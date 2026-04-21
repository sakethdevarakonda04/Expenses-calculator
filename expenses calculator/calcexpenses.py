import json
file = "expenses.json"
try:
    with open(file, "r") as f:
        data = json.load(f)
except:
    data = []
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly Summary")
    print("4. Exit")
    choice = input("Select option ")
    if choice == "1":
        date = input("Date (dd-mm-yyyy): ")
        print("\n1.Food  2.Travel  3.Bills  4.Others")
        cat_choice = input("Choose category: ")
        if cat_choice == "1":
            category = "Food"
        elif cat_choice == "2":
            category = "Travel"
        elif cat_choice == "3":
            category = "Bills"
        else:
            category = "Others"
        amount = float(input("Amount: "))
        desc = input("Description: ")
        data.append({
            "date": date,
            "category": category,
            "amount": amount,
            "desc": desc
        })
        with open(file, "w") as f:
            json.dump(data, f) 
        print("Expense added")
    elif choice == "2":
        for i in data:
            print(i)
    elif choice == "3":
        total = 0
        category_sum = {}
        for i in data:
            total += i["amount"]
            cat = i["category"]
            if cat in category_sum:
                category_sum[cat] += i["amount"]
            else:
                category_sum[cat] = i["amount"]
        print("\nTotal Spent:", total)
        print("Category Wise:", category_sum)
    elif choice == "4":
        break
    else:
        print("Invalid choice")
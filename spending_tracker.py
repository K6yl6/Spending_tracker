import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = "expenses.csv"

def add_expense():
    category = input("Enter category (e.g., Food, Rent, Fun): ")
    amount = float(input("Enter amount: "))
    
    df = pd.DataFrame([[category, amount]], columns=["Category", "Amount"])
    
    # Append to CSV
    if not os.path.exists(FILE_NAME):
        df.to_csv(FILE_NAME, index=False)
    else:
        df.to_csv(FILE_NAME, mode='a', header=False, index=False)
    print("Expense added successfully!\n")

def view_summary():
    if not os.path.exists(FILE_NAME):
        print("No data found.")
        return

    df = pd.read_csv(FILE_NAME)
    summary = df.groupby("Category")["Amount"].sum()
    print("\n--- Spending Summary ---")
    print(summary)
    
    # Plotting
    summary.plot(kind='bar', color='skyblue')
    plt.title("Expenses by Category")
    plt.ylabel("Amount")
    plt.show()

def list_expenses():
    if not os.path.exists(FILE_NAME):
        print("No data found.")
        return

    df = pd.read_csv(FILE_NAME)
    filt = input("Enter category to filter (leave blank for all): ").strip()
    if filt:
        filtered = df[df['Category'].str.lower() == filt.lower()]
    else:
        filtered = df

    if filtered.empty:
        print("No matching expenses.")
    else:
        print("\n--- Expenses ---")
        print(filtered.to_string(index=False))
    print()

while True:
    choice = input("1. Add Expense\n2. View Summary\n3. List Expenses\n4. Exit\nChoose: ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_summary()
    elif choice == '3':
        list_expenses()
    else:
        break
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

while True:
    choice = input("1. Add Expense\n2. View Summary\n3. Exit\nChoose: ")
    if choice == '1': add_expense()
    elif choice == '2': view_summary()
    else: break
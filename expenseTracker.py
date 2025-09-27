"""
    Problem Statement: Build a command-line expense tracker where users can log their expenses and view their financial status.

    Steps to Complete:

    Use a list or dictionary to store expense records.
    Implement functions to add, view, and delete expenses.
    Allow users to view their total expenses.
    Tools/Datasets/Platforms:

    Programming Language: Python 3.x.
"""

import datetime

expenses = []

def add_expenses():
    try:
        amount = int(input("Enter Expense Amount: "))
        category = input("Enter Category (e.g. Food, Travel, Bill): ")
        note = input("Enter a Note/Description: ")
        date = datetime.date.today().strftime("%d-%m-%Y")

        expense_lis = {
            "date": date,
            "category": category.capitalize(),
            "amount": amount,
            "note": note.capitalize()
        }
        expenses.append(expense_lis)
        print("\tExpense Added Successfully!")
    except Exception as e:
        print(e)


def view_expenses():
    if not expenses:
        print("No Expenses Recorded Yet!!")
        return
    print("\t----Expense Record----")
    for i,j in enumerate(expenses,1):
        print(f"{i}. {j['date']} | {j['category']} | {j['amount']} | {j['note']}")


def delete_expenses():
    view_expenses()
    if not expenses:
        return
    try:
        choice = int(input("Enter The Entry You Want To Delete-> "))
        if choice >= 1 and choice <= len(expenses):
            removed_entry = expenses.pop(choice - 1)
            print(f"The Entry No. {choice}:{removed_entry} is deleted!")
        else:
            print("Wrong Choice!")
    except Exception as e:
        print(e)

def main():
    
    while(True):
        print("-"*25,end="")
        print("Expense Tracker",end="")
        print("-"*25)
        print("\tOptions")
        print("1. Add Expenses")
        print("2. Delete Expenses")
        print("3. View expenses")
        print("4. Exit")
        choice = int(input("Enter Your Choice (1-4):"))

        if choice == 1:
            add_expenses()
        elif choice == 2:
            delete_expenses()
        elif choice == 3:
            view_expenses()
        elif choice == 4:
            print("Exiting!!!")
            break
        else:
            print("Invalid Choice! Try Again...")

if __name__ == '__main__':
    main()
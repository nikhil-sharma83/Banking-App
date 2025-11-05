import os
import questionary
import random
from datetime import datetime

user = {}

def gen_account_number():
    generate = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    return generate



def ex_it():
    main_menu()

def deposit_money(verify_account):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"Account {verify_account}")
    current = int(user[verify_account]["Amount"])
    print(f"This is your current balance: {current}")
    deposit = int(input("enter the amount you want to deposit: ").strip().rstrip())
    if deposit <= 0:
        print("Please enter a valid amount to deposit")
    else: 
        new_balance = current + deposit
        user[verify_account]["Amount"] = new_balance
        present = datetime.now().strftime("%Y-%m-%d")
        present_time = datetime.now().strftime("%I:%M %p")
        transaction = {
            "Type": "Deposit",
            "Amount": deposit,
            "Date": present,
            "Time": present_time,
            "Balance": new_balance
        }

        if "transaction" in user[verify_account]:
            user[verify_account]["transaction"].append(transaction)

        print(f"Your deposit of amount {deposit} is successful")
        print(f"Your new balance is {new_balance}")

        input("Press enter to go back to the user specific menu")
        user_specific(verify_account)

def withdraw_money(verify_account):
    os.system('cls' if os.name == 'nt' else 'clear')
    current = int(user[verify_account]["Amount"])
    withdraw = int(input("Please Enter your amount you want to withdraw: ").strip().rstrip())

    if withdraw <= 0:
        print("Please enter a valid amount to withdraw: ")
    elif withdraw > current: 
        print("Insufficient balance")
    else:
        new_balance = current - withdraw
        user[verify_account]["Amount"] = new_balance
        present = datetime.now().strftime("%Y-%m-%d")
        present_time = datetime.now().strftime("%I:%M %p")
        transaction = {
            "Type": "Withdraw",
            "Amount": withdraw,
            "Date": present,
            "Time": present_time,
            "Balance": new_balance
        }

        if "transaction" in user[verify_account]:
            user[verify_account]["transaction"].append(transaction)

        print(f"Your withdraw amount of {withdraw} is successful")
        print(f"Your new balance is {new_balance}")
        
        input("Press enter to go back to the user specific menu")
        user_specific(verify_account)

def transaction_history(verify_account):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"Transaction History for - Account: {verify_account}")
    
    if "transaction" not in user[verify_account] or not user[verify_account]["transaction"]:
        print("No transactions yet")
    else:
        print("-" * 60)
        print(f"{'Date':<12} {'Time':<10} {'Type':<10} {'Amount':<10} {'Balance'}")
        print("-" * 60)
        for t in user[verify_account]["transaction"]:
            print(f"{t['Date']:<12} {t['Time']:<10} {t['Type']:<10} ₹{t['Amount']:<9} ₹{t['Balance']}")
    
    input("\nPress enter to go back to the user specific menu")
    user_specific(verify_account)





def show_details(verify_account):
    os.system('cls' if os.name == 'nt' else 'clear')
    data = user[verify_account]
    print(f"Account: {verify_account}\n")
    for k, v in data.items():
        print(f"{k}: {v}")
    input("\nPress Enter to go back to the User specific Menu")
    user_specific(verify_account)

def user_specific(verify_account):
    os.system('cls' if os.name == 'nt' else 'clear')
    user_specific_menu = questionary.select(
        "Welcome to user specific menu",
        choices=[
            "Account Details",
            "Deposit Money",
            "Withdraw Money",
            "Transaction History",
            "Exit"
        ]
    ).ask()
    if user_specific_menu  == "Account Details":
        show_details(verify_account)
    elif user_specific_menu == "Deposit Money":
        deposit_money(verify_account)
    elif user_specific_menu == "Withdraw Money":
        withdraw_money(verify_account)
    elif user_specific_menu == "Transaction History":
        transaction_history(verify_account)
    else: 
        ex_it()

def login_account():
    os.system('cls'if os.name == 'nt' else 'clear')
    verify_account = input(" Enter your account number: ")
    if verify_account in user:
        print("You logined sucessfully")
        user_specific(verify_account)
        
    else: 
        print("Account not found")
        input("Press enter to continue Main menu")
        main_menu()


def update_information():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nPlease enter your account number")
    accouNt = input("\nAccount Number: ").strip().rstrip()
    if accouNt in user: 
        account_Data = user[accouNt]
        print("\n----You current information")
        for key, value in account_Data.items():
            print(f"{key}: {value}")
            print("\nPress Enter to keep the old value.\nType the new value to change the present value")
    for key in account_Data:
        new_value = input(f"{key} (Current: {account_Data[key]}): ").strip().rstrip()
        if new_value != "":
            account_Data[key] = new_value
    user[accouNt] = account_Data
    print("\nYour information has been sucessfully updated")
    input("\nPress Enter to return to the main menu...")
    main_menu()



def create_account():
        name = input("Enter your Full Name: ").strip().title()
        age = input("Enter your age: ").strip()
        phone = input("Enter your phone number: ").strip()
        gmail = input("Enter your Gmail ID: ").strip()
        gender = input("Specify your gender: ").strip()
        address = input("Enter your address: ").strip()
        occupation = input("Enter your occupation: ").strip()
        amount = int(input("Enter the amount you want to deposit: ").strip())
        account = gen_account_number()

        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n--- Account Information ---")
        print(f"Name: {name}")
        print(f"Phone Number: {phone}")
        print(f"Age: {age}")
        print(f"Gmail: {gmail}")
        print(f"Gender: {gender}")
        print(f"Address: {address}")
        print(f"Occupation: {occupation}")
        print(f"Amount Deposited: {amount}")
        print(f"Account Number: {account}\n")
    
        askUserToSaveData = questionary.select(
            "Are you sure you want to save the given data?",
            choices=["Yes", "No", "Edit the data"]
        ).ask()
        if askUserToSaveData == "Yes":
            user[account] = {
                "Name": name,
                "Phone": phone,
                "Age": age,
                "Gmail": gmail,
                "Gender": gender,
                "Address": address,
                "Occupation": occupation,
                "Amount": amount,
                "transaction": []
            }
            print("\nYour account has been successfully saved!")
            input("\nPress Enter to return to the main menu...")
            os.system('cls' if os.name == 'nt' else 'clear')
            main_menu()

        elif askUserToSaveData == "No":
            main_menu()
        elif askUserToSaveData == "Edit the data":
            create_account()


def delet_account():
    os.system('cls' if os.name == 'nt' else 'clear')
    acc = input("Please Enter your account number ").strip().rstrip()

    if acc not in user:
        print(f"Your account with account number {acc} is no found")
        input("\n Press enter to go to the main menu")
        main_menu()
    data = user[acc]
    print(f"\nAccount with account number {acc} found")
    for k , v in data.items():
        print(f"{k}: {v}")
    confirm = questionary.select("Please confirm to delete your account",
                                 choices = [
                                     "Yes", 
                                     "No"

                                 ]).ask()
    if confirm == "Yes":
        del user[acc]
        print(f"\n Your account with account number {acc} has been sucessfully deleted")
        input("Press enter to continue Main menu")
        main_menu()
    else: 
        print("\n Deletion has been cancelled")
        input("\n press enter to continue main menu")
        main_menu()

def main_menu():
    os.system('cls' if os.name == 'nt' else 'clear')
    menu = questionary.select(
        'This is the Main Menu — Choose your option:',
        choices=[
            "Create Account",
            "Login Account",
            "Forget the account number",
            "Update information",
            "Delete Account",
            "Exit"
        ]
    ).ask()



    if menu == "Create Account":
        create_account()

    elif menu == "Login Account":
        os.system('cls' if os.name == 'nt' else 'clear')
        login_account()

    elif menu == "Forget the account number":
        os.system('cls' if os.name == 'nt' else 'clear')
        for_got()
        

    elif menu == "Update information":
        print("Update information feature coming soon.")
        os.system('cls' if os.name == 'nt' else 'clear')
        update_information()

    elif menu == "Delete Account":
        delet_account()
        
        

    elif menu == "Exit":
        print("\nThank you for visiting the Bank of Nikhil Sharma.")
        print("Goodbye!\n")
        exit()


def for_got():
    name = input("Enter the name you registered: ").strip()
    age = input("Enter the age you registered: ").strip()
    phone = input("Enter the phone number you registered: ").strip()
    gmail = input("Enter the Gmail ID you registered: ").strip()

    got_for = []

    for nikhiL, things in user.items():
        store_name = things["Name"]
        store_age = things["Age"]
        store_phone = things["Phone"]
        store_gmail = things["Gmail"]

        if (store_name == name and
            store_age == age and
            store_phone == phone and
            store_gmail == gmail):
            got_for.append(nikhiL)

    os.system('cls' if os.name == 'nt' else 'clear')

    if got_for:
        print(f"\n Account found: {got_for[0]}")
    else:
        print(" No account found with that information.")

    input("\nPress Enter to return to the main menu...")
    os.system('cls' if os.name == 'nt' else 'clear')
    main_menu()


# ----- Program Entry Point -----
os.system('cls' if os.name == 'nt' else 'clear')
print("Welcome to the Bank of Nikhil Sharma\nPlease choose an option to continue.\n")

option = questionary.select(
    "Do you want to open the Main Menu?",
    choices=["Select Yes", "Select No"]
).ask()

if option == "Select Yes":
    os.system('cls' if os.name == 'nt' else 'clear')
    main_menu()

elif option == "Select No":
    print("Then you can close the terminal.\n")

else:
    print("Unexpected input. Please restart the program.")

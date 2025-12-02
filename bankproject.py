from datetime import datetime
import time

main_balance = 0.0 
savings_balance = 0.0

transactions = []

USER_PASSWORD = "2809"

def authorize():
    for _  in range(3):
        password = input("Enter your password: ")
        time.sleep(1.5)
        if password == USER_PASSWORD:
            print("\nAccess granted!")
            return True
        print("Wrong password!")
    print("Access denied!")
    return False

def log_transactions(type_, amount):
    transactions.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": type_,
        "amount": amount
    })

def show_balance():
    print("\nAccount Balances ")
    print(f"Main account balance: {main_balance}")
    print(f"Savings account balance: {savings_balance}")
    time.sleep(1.5)

def show_last_transcations(n=3):
    if not transactions:
        print("No transaction yet.")
        return
    print(f"\nLast {n} Transactions ")
    for  t in transactions[-n:]:
        print(f"{t['date']} | {t['type']} | {t['amount']}")
    time.sleep(1.5)

def show_history():
    if not transactions:
        print("No transactions yet.")
        return
    print("\nFull Trancastion History ")
    for t in transactions:
        print(f"{t['date']} | {t['type']} | {t['amount']}")
    time.sleep(1.5)

def financial_report_detail():
    print("\nFinancial Report ")    
    print(f"Main account balance: {main_balance}") 
    print(f"Savings account balance: {savings_balance}")
    total = main_balance + savings_balance
    time.sleep(1)
    print(f"Number of transactions: {len(transactions)}")
    if transactions:
        last = transactions[-1]
        print(f"Last transaction: {last['date']} | {last['type']} | {last['amount']}")
    else:
        print("No transaction yet.")
    time.sleep(1.5)

def deposit():
    global main_balance
    amount = float(input("How much do you want to deposit?"))
    main_balance += amount
    log_transactions("Deposit", amount)
    time.sleep(1)
    print(f"Deposited {amount} succesfully!")
    show_balance()
    show_last_transcations()

def withdraw():
    global main_balance
    amount = float(input("How much do you want to withdraw?"))

    if amount <= main_balance:
        main_balance -= amount
        log_transactions("Withdraw", amount)
        time.sleep(1)
        print(f"Withdraw", amount)
    else:
        print("Not enough funds!")
    show_balance()
    show_last_transcations

def transfer():
    global main_balance, savings_balance
    print("1. Main to Savings")
    time.sleep(0.5)
    print("2. Savings to Main")
    choice = input("Choose option: ")
    amount = float(input("Enter amount to transfer: "))
    time.sleep(1)

    if choice == "1":
        if amount <= main_balance:
            main_balance -= amount
            savings_balance += amount
            log_transactions("Transfer Main to Savings", amount)
            print(f"{amount} transferred to Savings succesfully!")
        else: 
            print("Not enough funds in Main account!")
    elif choice == "2":
        if amount <= savings_balance:
            savings_balance -= amount
            main_balance += amount
            log_transactions("Transfer Savings to Main", amount)
            print(f"{amount} transferred to Main succesfully!")
        else:
            print("Not enough funds in Savings account!")
    else:
        print("Invalid choice!")

    show_balance()
    show_last_transcations

def currency_calc():
    print("\nCurrency Calculator ")
    print("1. USD to EUR")
    print("2. EUR to USD")
    choice = input("Choose option: ")

    if choice == "1":
        usd = float(input("Enter amount in USD: "))
        time.sleep(1)
        eur = usd *0.86
        print(f"{usd} USD = {eur:.2f} EUR")
    elif choice == "2":
        eur = float(input("Enter amount in EUR: "))
        time.sleep(1)
        usd = eur *1.16
        print(f"{eur} EUR = {usd:.2f} USD")
    else:
        print("Invalid choice!")

def financial_report():
    while True: 
        print("\nMENU ")
        time.sleep(1)
        print("1. Deposit money")
        print("2. Withdraw money")
        print("3. Check balance")
        print("4. Transfer between accounts")
        print("5. Show full transaction history")
        print("6. Financial report")
        print("7. Currency Calculator")
        print("8. Exit")
        time.sleep(1.5)

        user_choice = input("Choose an option:")
        time.sleep(1.5)

        if user_choice == "1":
            deposit()
        elif user_choice == "2":
            withdraw()
        elif user_choice == "3":
            show_balance()
            show_last_transcations()
        elif user_choice == "4":
            transfer()
        elif user_choice == "5":
            show_history()
        elif user_choice == "6":
            financial_report_detail()
        elif user_choice == "7":
            currency_calc()
        elif user_choice == "8":
            print("Exiting...")
            break
        else:
            print("Invalid option!")    
        
if __name__ == "__main__":
    if authorize():
        print("\nWelcome! ")
        show_balance()
        show_last_transcations()
        financial_report()
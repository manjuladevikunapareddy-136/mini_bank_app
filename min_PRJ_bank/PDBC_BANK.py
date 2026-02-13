import pymysql
import random

print("Connecting to MySQL database...")
con = pymysql.connect(
    host='localhost',
    user='root',
    password='Manju@123'
)
cursor = con.cursor()

print("Creating database and table...")
cursor.execute('CREATE DATABASE IF NOT EXISTS mini_bank_db')
cursor.execute('USE mini_bank_db')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Customers(
    Holder_name VARCHAR(50),
    Aadhar_no BIGINT,
    Phone_no BIGINT,
    IFSC_CODE VARCHAR(20),
    Account_no BIGINT,
    ACC_type VARCHAR(20),
    Balance DECIMAL(10,2)
)
''')

con.commit()

print("Database and table created successfully!")
class Bank:
    def create_acc(self):
        h_name = input('Enter the name of the holder: ')

        while True:
            try:
                Aadhar_no = int(input('Enter the aadhar number (digits only): '))
                break
            except ValueError:
                print("Invalid input! Please enter digits only.")

        while True:
            try:
                Phone_no = int(input('Enter the phone number (digits only): '))
                break
            except ValueError:
                print("Invalid input! Please enter digits only.")

        IFSC_CODE = input('Enter the IFSC code: ')

        # Prevent duplicate account numbers
        while True:
            Acc_no = random.randint(1000000000, 9999999999)
            cursor.execute('SELECT Account_no FROM Customers WHERE Account_no=%s', (Acc_no,))
            if not cursor.fetchone():
                break

        while True:
            Acc_type = input('Select account type ==> savings / zero: ').lower()
            if Acc_type in ('savings', 'zero'):
                break
            else:
                print("Invalid type! Choose 'savings' or 'zero'.")

        Balance = 500 if Acc_type == 'savings' else 100

        sql = '''
        INSERT INTO Customers
        (Holder_name, Aadhar_no, Phone_no, IFSC_CODE, Account_no, ACC_type, Balance)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''

        cursor.execute(sql, (h_name, Aadhar_no, Phone_no, IFSC_CODE, Acc_no, Acc_type, Balance))
        con.commit()
        print(f'Account created successfully! Your account number is: {Acc_no}')

    def deposit(self):
        try:
            Acc_no = int(input('Enter the account number: '))
            amount = float(input('Enter the deposit amount: '))
            if amount <= 0:
                print("Deposit amount must be positive!")
                return
        except ValueError:
            print("Invalid input!")
            return

        d_sql = 'UPDATE Customers SET Balance = Balance + %s WHERE Account_no = %s'
        cursor.execute(d_sql, (amount, Acc_no))
        con.commit()
        print(f'Deposited {amount} into account {Acc_no}')

    def withdraw(self):
        try:
            Acc_no = int(input('Enter the account number: '))
            amount = float(input('Enter the withdrawal amount: '))
            if amount <= 0:
                print("Withdrawal amount must be positive!")
                return
        except ValueError:
            print("Invalid input!")
            return

        w_sql = 'SELECT Balance FROM Customers WHERE Account_no=%s'
        cursor.execute(w_sql, (Acc_no,))
        result = cursor.fetchone()
        if result:
            current_balance = result[0]
            if amount <= current_balance:
                w_sql = 'UPDATE Customers SET Balance = Balance - %s WHERE Account_no = %s'
                cursor.execute(w_sql, (amount, Acc_no))
                con.commit()
                print(f'Withdrawn {amount} from account {Acc_no}')
            else:
                print("Insufficient balance!")
        else:
            print("Account not found!")

    def check_balance(self):
        try:
            Acc_no = int(input('Enter the account number: '))
        except ValueError:
            print("Invalid account number!")
            return

        b_sql = 'SELECT Balance FROM Customers WHERE Account_no = %s'
        cursor.execute(b_sql, (Acc_no,))
        result = cursor.fetchone()
        if result:
            print(f'Current balance for account {Acc_no} is: {result[0]}')
        else:
            print("Account not found!")

    def show_account(self):
        try:
            Acc_no = int(input('Enter the account number: '))
        except ValueError:
            print("Invalid account number!")
            return

        sql = 'SELECT * FROM Customers WHERE Account_no = %s'
        cursor.execute(sql, (Acc_no,))
        result = cursor.fetchone()
        if result:
            print("\n--- Account Details ---")
            print("Holder Name   :", result[0])
            print("Aadhar Number :", result[1])
            print("Phone Number  :", result[2])
            print("IFSC Code     :", result[3])
            print("Account Number:", result[4])
            print("Account Type  :", result[5])
            print("Balance       :", result[6])
            print("------------------------\n")
        else:
            print("Account not found!")

# ----------------------------
# 4️⃣ Menu System
# ----------------------------
obj = Bank()

while True:
    print('''
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Show Account Details
6. Exit
''')
    try:
        choice = int(input('Enter your choice: '))
    except ValueError:
        print("Invalid input! Please enter a number from 1-6.")
        continue

    if choice == 1:
        obj.create_acc()
    elif choice == 2:
        obj.deposit()
    elif choice == 3:
        obj.withdraw()
    elif choice == 4:
        obj.check_balance()
    elif choice == 5:
        obj.show_account()
    elif choice == 6:
        print('Thank you for using our banking system!')
        break
    else:
        print('Invalid choice! Please try again.')

con.close()

        
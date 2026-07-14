# ---- BANKING MANAGEMENT SYSTEM ----- 

import mysql.connector

con = None
crsr = None

con = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Your_password',
    database = 'pdbc'
)
crsr = con.cursor()

def create_acc():
    name = input("enter account name: ")
    amount = int(input("enter amount: "))

    query = '''
                insert into accounts(cust_name,balance) values(%s,%s)
            '''
    crsr.execute(query,(name,amount))
    con.commit()
    print("account created successfully!")

# create_acc()

def deposit():
    acc_no = int(input("enter acc no: "))
    amount = int(input("enter amount: "))

    if amount > 0 :
        query = '''
                    update accounts
                    set balance = balance+%s
                    where acc_no = %s;
                '''
        crsr.execute(query,(amount,acc_no))
        con.commit()
        print("amount deposited successfully!")
        check_balance()
    else:
        print("Invalid amount..please deposit greater than zero")

# deposit()
def withdraw():
    acc_no = int(input("enter acc no : "))
    amount = int(input("enter amount: "))
    
    query1 = '''
                select balance from accounts
                where acc_no = %s;
             '''
    crsr.execute(query1,(acc_no,))
    res = crsr.fetchone()

    if res != None:
        balance = res[0]
        if balance >= amount:
            bal_qu = '''
                        update accounts
                        set balance = balance - %s
                        where acc_no = %s;
                    '''
            crsr.execute(bal_qu,(amount,acc_no))
            con.commit()
            print("amount withdraw successfully!")
            check_balance()
        else:
            print("insufficient balance..")
    else:
        print("account not found!")
# withdraw()

def check_balance():
    acc_no = int(input("enter acc no: "))
    c_b = '''
                select * from accounts
                where acc_no = %s;
            '''
    crsr.execute(c_b,(acc_no,))
    res = crsr.fetchone()

    if res != None:
        print("Account No. : ",res[0])
        print("Account Holder name: ",res[1])
        print("Account balance: ",res[2])

        print("--------------------------")
    else:
        print("Account not found!")

    con.commit()

# check_balance()

def transfer_money():
    sender = int(input("enter sender acc no. :"))
    receiver = int(input("enter receiver acc no. : "))
    amount = int(input("enter amount: "))

    ch_b = '''
                select balance from accounts 
                where acc_no = %s;
           '''
    crsr.execute(ch_b,(sender,))
    res = crsr.fetchone()

    if res != None:
        balance = res[0]
        if balance >= amount:
            try:
                q_s = '''
                            update accounts 
                            set balance = balance - %s
                            where acc_no = %s;
                    '''
                crsr.execute(q_s,(amount,sender))

                q_r = '''
                            update accounts
                            set balance = balance + %s
                            where acc_no = %s
                    '''
                crsr.execute(q_r,(amount,receiver))
                con.commit()
                print("Amount transferred successfully!")
            except Exception as e:
                print(e)
                con.rollback()
                print("Transaction Failed!")
        else:
            print("Insufficient balance")
    else:
        print("Account not found!")

# transfer_money()
def delete_acc():
    acc_no = int(input("enter acc no. : "))
    dele = '''
            delete from accounts
            where acc_no = %s;
           '''
    crsr.execute(dele,(acc_no,))
    if crsr.rowcount == 1:
        con.commit()
        print("Account Deleted Successfully!")
    else:
        print("Account not found!")

def view_all_accnts():
    v_a_c = '''
                select * from accounts;
            '''
    crsr.execute(v_a_c)
    rows = crsr.fetchall()

    print("<------- VIEW ALL ACCOUNTS -------->")
    for row in rows:
        print("ACCOUNT NO. : ",row[0])
        print("ACCOUNT HOLDER NAME: ",row[1])
        print("ACCOUNT BALANCE: ",row[2])
        print("-----------------------------")

    con.commit()

print("<====== WELCOME TO BANKING MANAGEMENT SYSTEM ======>")

while True:
    print("\n1. select to create account ")
    print("2. select to deposit money ")
    print("3. select to withdraw money ")
    print("4. select to check balance ")
    print("5. select to transfer money ")
    print("6. select to delete account ")
    print("7. select to view all accounts ")
    print("8. Exit")

    choice = int(input("enter choice: "))

    match choice:
        case 1: create_acc()
        case 2: deposit()
        case 3: withdraw()
        case 4: check_balance()
        case 5: transfer_money()
        case 6: delete_acc()
        case 7: view_all_accnts()
        case 8: 
            print("ThankYou, visit again")
            if crsr != None:
                crsr.close()
            if con != None:
                con.close()
            break
        case _:
            print("Invalid choice,Try Again..!")
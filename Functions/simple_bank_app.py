### Creating variable to hold data from database
balance : float = 0.0
acct_number :str = '1234567890'
acct_name : str = 'Joun Doe'
user_pin : str = '1234'

def save_money(account_number:str, account_name : str,  pin: str , deposit:float):

        if account_number == acct_number and account_name == acct_name and pin == user_pin:
           global balance 

           balance += deposit
           print(f'You have successfully saved {deposit} into your account')
        else:
           print('Invalid account number or account name or pin')
        

def withdraw_money(account_number:str, account_name: str,
                    pin:str , amount:float):
        if account_number == acct_number and account_name == acct_name and pin == user_pin:
            global balance 
            if balance >= amount:
              balance -= amount
              return f'You have successfully withdrawn {amount} from your account'
            else:
               return 'Insufficient balance'
            
        else:
            return 'Invalid account number or account name or pin'
            
    
def check_balance(account_number:str, account_name:str, pin:str):
        if account_number == acct_number and account_name == acct_name and pin == user_pin:
           global balance 

           return f'Your account balance is {balance}'
        else:
 
            return 'Invalid account number or account name or pin'






print('Press 1 To Save money')
print('Press 2 To Withdraw money')
print('Press 3 To Check Balance')
user_option = input('Enter a number >> ')
if user_option == '1':
    save_money('1234567890', 'Joun Doe', '1234', 5000000)
elif user_option == '2':   
        print(withdraw_money('1234567890', 'Joun Doe', '1234', 500))
elif user_option == '3': 
        print(check_balance('1234567890', 'Joun Doe', '1234'))
else:
        print('Invalid option')


        


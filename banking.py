
name = str(input("Enter your name  : "))
acc_no = int(input("Enter your account number  :  "))
acc_bal = float(input("Enter your account opening amount  :  "))
  




class Lanj_FL:
   def __init__(self,name, acc_no,acc_bal):
     try:
       self.name = name 
       self.acc_no = acc_no
       self.acc_bal = acc_bal
       self.transaction = []
       self.transaction.append(f"Account opening balance {acc_bal}")
       
     except Exception as err:
       print(f"An error occurred as {err}")
   
   
   def show_balance(self):
     try:
       print("="*35)
       print(f"Name = {self.name}")
       print(f"Account number = {self.acc_no}")
       print(f"Total balance = {self.acc_bal}")
       print("="*35)
       print('     Transaction History')
       print("-"*35)
       for item in self.transaction:
         print(f"     {item}")
       print("="*35)
     except Exception as err:
       print(f"An error occurred as {err}")
   
   def credit_amm(self,amount):
     try:
       self.acc_bal += amount
       print(f"Amount has been credited successfully    {amount}")
       self.transaction.append(f"credited     {amount}")
       print(f"\n Now your Total balance is {self.acc_bal}")
     except Exception as err:
       print(f"An error occurred as {err}")
   
   def debit_amm(self,amount):
     try:
       if amount > self.acc_bal :
         print("Invalid request ! Your account balance is not sufficient ")
         print(f"\n Your acc balance is {self.acc_bal}")
       else:
         self.acc_bal -= amount
         print(f"{amount} successfully debited")
         self.transaction.append(f"Debited     {amount}")
         print(f"\n Now your Total balance is {self.acc_bal}") 
     except Exception as err:
       print(f"An error occurred as {err}")
     


var = Lanj_FL(name,acc_no ,acc_bal) 



print("="*45)
print("      Welcome to Lanj Finance Limited")
print("="*45)
while True:
   print("Enter 1 for check balance ")
   print("Enter 2 for credit amount ")
   print("Enter 3 for debit amount ")
   print("Enter 4 for exit  ")
   
   try:
     k = int(input("Enter your choice : "))
   
     if k > 4 or k < 1 :
       print("\nInvalid choice ! Please enter number between 1-4 \n")
     elif k == 1 :
       var.show_balance()
     elif k == 2 :
       e = float(input("Enter your amount for credit :"))
       var.credit_amm(e)
     elif k == 3 :
       q = float(input("Enter your amount for debit  :"))
       var.debit_amm(q)
     elif k == 4:
       break
   except Exception as err:
     print(f"An error occurred as {err}")


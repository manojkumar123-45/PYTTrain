#to store the details of a bank account, we can use a dictionary. A dictionary is a collection of key-value pairs, where each key is unique and maps to a specific value. In this example, we will create a dictionary to store the account holder's name, balance, and account type.
account = {
    "account_holder": "Manoj",
    "balance": 25000,
    "account_type": "Savings"
}
for key, value in account.items():
    print(key, ":", value)
#employee details 
employee = {
    "name": "Manoj",
    "salary": 30000,
    "department": "IT"
}

for key, value in employee.items():
    print(key)

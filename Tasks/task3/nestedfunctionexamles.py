# def outer_function():
#     print("This is the outer function.")

#     def inner_function():
#         print("This is the inner function.")

#     inner_function()

# outer_function()


#example2
# def welcome():
#     def messsage():
#         print("Welcome to the world of Python!")
#     messsage()
# welcome()

#example3
# def student_details():
#     def student_name():
#         print("Student Name: Manoj")
#     def student_age():
#         print("Student Age: 20")

#     student_name()
#     student_age()
# student_details()

#example4
# def caluculator():


#     def add(a, b):
#         return a + b

#     def subtract(c, d):
#         return c - d

#     add1 = add(5, 6)
#     sub1 = subtract(6, 7)
#     print(add1)
#     print(sub1)

# caluculator()

#employee_salary
# def employee_salary(a):
#     def calculate_bonus():
#         bonus = a*0.10
#         return bonus
#     calc1=calculate_bonus()
#     print(a)
#     print(calc1)

# employee_salary(50000)

##shoppingdiscount
# def shopping(product_price):

#     def calculate_discount():
#         discount = product_price * 0.20
#         return discount

#     def final_price(discount):
#         final = product_price - discount
#         return final

#     discount1 = calculate_discount()
#     final1 = final_price(discount1)

#     print("Product Price:", product_price)
#     print("Discount:", discount1)
#     print("Final Price:", final1)


# shopping(1000)

# bankaccount
# def bank_account(initial_balance):
#        def deposit(a):
#         return initial_balance+a
#        def withdraw(bal, b):
#         return bal-b
        
#        def check_balance(bal2):
#         return bal2
#        d1=deposit(1000)
#        w1=withdraw(d1,500)
#        c1=check_balance(w1)
#        print("Deposit:", d1)
#        print("Withdrawal:", w1)
#        print("Check Balance:", c1)
# bank_account(5000)    

# example 8 - return a closure from the outer function
# def outer_function(greeting):
#     def hello(name):
#         print(f"{greeting}, {name}!")

#     return hello


# a = outer_function("Hello")
# say_hello2 = outer_function("Hi")
# a("Manoj") 
# say_hello2("Rahul")  

#example9
def employee_bonus(bonus_percent):
    def caluculate_bonus(salary):
        bonus=salary*bonus_percent
        return bonus
    return caluculate_bonus
a=employee_bonus(0.10)
b=employee_bonus(0.20)
bonus1 =a(50000)
bonus2 =b(50000)
print("Bonus 1:", bonus1)
print("Bonus 2:", bonus2) 

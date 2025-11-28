# try:
#     num = int(input("Enter a number: "))
#     result = 10 / num
# except ZeroDivisionError:
#     print('error: division by zero is impossible!')
# except ValueError:
#     print('error: you must enter a number!')
#
# ==================================================
from logging import exception

# try: # цикл для обработки ошибок
#     file = open("data.txt", 'r')
#     content = file.read()
# except FileNotFoundError:
#     print("File not found.")
# finally:
#     file.close()
#     print('this block of code will always be run')

# # ==================================================
# try:
#     x = 10 / 0
# except Exception as e:
#     print(f'Error: {e}')

# # ==================================================
# try:
#     age = int(input('enter your age: '))
#     if age < 18:
#         raise ValueError('your age is too young')
#     else:
#         print('entry permitted')
# except ValueError as e:
#     print(f'Error: {e}')

# # ==================================================

# try:
#     step = 'getting an age'
#     age = int(input('enter your age: '))
#
#     step = 'open file'
#     file = open('data.txt', 'r')
#
#     step = 'division'
#     x = 10 / 0
# except Exception as e:
#     print(f'Error: {e}')
#     print(f'Error in step: {step}')
# else:
#     print('else - !!!')
# finally:
#     print('This block of code will always be run!')

# # ==================================================

# def withdraw(amount, balance):
#     if amount > balance:
#         raise ValueError('insufficient funds in the balance')
#     return balance - amount
#
# try:
#     current_balance = 200
#     withdraw_amount = 150
#     new_balance = withdraw(withdraw_amount, current_balance)
#     print(f'Successful removal. New balance: {new_balance}')
# except ValueError as e:
#     print(f'Error: {e}')

# ====================================================

# student = {'name': 'John', 'age': 25}
#
# try:
#     key = input('enter the field(name, age, city): ')
#     print(f'value: ', student[key])
# except KeyError:
#     print('Error: there is no such field')

# ====================================================

try:
    input_data = input('Enter numbers separated by commas: ')
    numbers = []
    for number in input_data.split(','):
        numbers.append(int(number.strip()))
    print(f'List: {numbers}')
except ValueError:
    print('the string does not contain a number')




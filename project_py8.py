# string1 = '12345'
# string2 = '123a45'
# string3 = '67890'
# string4 = '123 45'
#
# print(string1.isdigit()) #для проверки есть-ли цифры в строке
# print(string2.isdigit())
# print(string3.isdigit())
# print(string4.isdigit())

# user_input = input('enter a number: ')
# if user_input.isdigit():
#     number = int(user_input)
#     print(f'you entered {number}')
# else:
#     print('enter a valid number')

# user_input = input('enter a number: ')
#
# while True:
#     user_input = input('enter a number: ')
#     if user_input.isdigit():
#         number = int(user_input)
#         print(f'you entered: {number}')
#         break
#     else:
#         print('please, enter a valid number')

# =====================================================
#
# while True:
#     num1 = input("enter a first number: ")
#     if num1.isdigit():
#         num1 = int(num1)
#     else:
#         print("enter correct number")
#         continue
#
#     operation = input("enter a operation(+, -, *, /): ")
#     if operation not in ["+", "-", "*", "/"]:
#         print("enter correct operation")
#         continue
#
#     num2 = input("enter a second number: ")
#     if num2.isdigit():
#         num2 = int(num2)
#     else:
#         print("enter correct number")
#         continue
#
#     if operation == "+":
#         print(f'result = {num1 + num2}')
#          break
#     elif operation == "-":
#         print(f'result = {num1 - num2}')
#          break
#     elif operation == "*":
#         print(f'result = {num1 * num2}')
#           break
#     elif operation == "/":
#         print(f'result = {num1 / num2}')
#         if num2 != 0:
#             print(f'result = {num1 / num2}')
#         else:
#             print('Division by zero is impossible!')

# ===========================================================

# s = ' Hello, World '
# uppercase_s = s.upper() # для перевода текста в верхний регистр
# lowercase_s = s.lower() # для перевода текста в нижний регистр
# strip_s = s.strip() #убирает пробелы в начале и в конце строки
# lstrip_s = s.lstrip() #убирает пробелы из левой части строки
# rstrip_s = s.rstrip() #убирает пробелы из правой части строки
# combo_s = s.strip().upper() # для комбинации двух функций
# print(s)
# print(uppercase_s)
# print(lowercase_s)
# print(strip_s)
# print(combo_s)

# ============================================
#
# 1. Запросить у пользователя номер месяца
# 2. Проверить если число
# 3. Проверить, что введеное значение находится в диапозоне от 1 до 12
# 4. В зависимости от введеного номера месяца вывести соответсвующий сезон
# 5. Если введеное значение не находится в диапозоне от 1 до 12, вывести соообщение об ошибке

# while True:
#     month = input('Enter month: ')
#
#     if month.isdigit():
#         month = int(month)
#         if 1 <= month <= 12:
#             if month in [12, 1, 2]:
#                 print('Winter')
#             elif month in [3, 4, 5]:
#                 print('Spring')
#             elif month in [6, 7, 8]:
#                 print('Summer')
#             elif month in [9, 10, 11]:
#                 print('Autumn')
#         else:
#             print('enter correct number between 1 and 12')
#             continue
#         break
#     else:
#         print('enter correct number')
# ===================================================

while True:
    secret_number = 7
    myNumber =input('Enter a number between 1 and 100: ')

    if myNumber.isdigit():
        myNumber = int(myNumber)

        if secret_number == myNumber:
            print('Congratulations! You win.')
            break
        elif secret_number < myNumber:
            print('Sorry! Secret number is less than your number.')
        elif secret_number > myNumber:
            print('Sorry! Secret number is greater than your number.')
    else:
        print('Enter correct number')


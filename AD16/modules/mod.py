''''''
#MODULE:
#module is the  simply a python file containing code
#why:1.large file
     #2.hard to maintain
     #3.difficult to reuse

     #modules:
     #reusability
     #organization
     #readability
     #collaboration
''''''
# import calculator

# print(calculator.add(1,2))
# print(calculator.sub(10,5))
#task:create a module named as greeting
# import greeting
# print(greeting.greet())

# #task2:
# #build the age calculator
# from datetime import date

# def calculate_age(birth_year, birth_month, birth_day):
#     today = date.today()
#     birth_date = date(birth_year, birth_month, birth_day)

#     years = today.year - birth_date.year
#     months = today.month - birth_date.month
#     days = today.day - birth_date.day

#     if days < 0:
#         months -= 1
#         prev_month = today.month - 1 or 12
#         prev_year = today.year if today.month > 1 else today.year - 1

#         if prev_month in [1, 3, 5, 7, 8, 10, 12]:
#             days += 31
#         elif prev_month in [4, 6, 9, 11]:
#             days += 30
#         else:  # February
#             leap = (prev_year % 4 == 0 and (prev_year % 100 != 0 or prev_year % 400 == 0))
#             days += 29 if leap else 28

#     if months < 0:
#         years -= 1
#         months += 12

#     return years, months, days


# # User input
# year = int(input("Enter birth year (YYYY): "))
# month = int(input("Enter birth month (MM): "))
# day = int(input("Enter birth day (DD): "))

# years, months, days = calculate_age(year, month, day)

# print(f"\nAge: {years} years, {months} months, {days} days")





''''''
#problemstatement:
#given an integer array arr of size N,find the count of elements whose value is greater than all of its prior elements.
#the 1st element is always considered in the count
#example:
#input:arr = {7,4,8,2,9}
#output:3
#
#



''''''
a = {1,2,3,4}
b ={5,6,7,8}
print(a|b)

''''''
a = {1,2,3,4}
b ={5,6,7,8}
print(a&b)
print(a.intersection(b))
''''''
a = {1,2,3,4}
b ={5,6,7,8}
print(a-b)
print(a.difference(b))

''''''
a = {1,2,3}
b = {2,3,4}
print(a^b)
''''''
a = {1,2,3,4}
b = {1,2}
print(b.issubset(a))
print(a.issuperset(b))

''''''
s = "ratna"
print(s.upper())




#sets:
s ={22,3,4}
#s.update({5})
s.pop()

print(s)
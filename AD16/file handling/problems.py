''''''
#a company wants to generate employee salary reports
#write a program to:
#1.accept employee details
#2.store them in employee.txt
#3.calculate total salary expenditure(total = 0+salary)
#4.display employee report 
#sample input:enter the emp name:ratna
#enter the salary:50000
#output: employee report
#ratna 50000
#

# class employeereport:
#     def add_employee(self):
#         try:
#             name = input("enter the name:")
#             salary = float(input("enter the salary:"))
#             with open("employee.txt","a") as file:
#                 file.write(name + " " + str(salary) + "\n")  
#             print("employee added")
#         except ValueError as e:
#             print("invalid input", e)
    
#     def generate_report(self):
#         total = 0
#         try:
#             with open("employee.txt","r") as file:
#                 for line in file:
#                     name, salary = line.split()  
#                     print(name, salary)
#                     total += float(salary)
#             print("total expenditure:", total)
#         except FileNotFoundError:
#             print("employee file missing")

# emp = employeereport()
# emp.add_employee()
# emp.generate_report()

''''''
#word frequency analyzer
#a company wants to analyze the text
#write a python program:
#1.read contents from data.txt
#2.count the frequency of each word
#3.display most repeated word
#4.handle the exceptions
''''''
# class wordanalyzer:
#     def analyzer(self):
#         try:
#            with open("new,txt","r")as file:
#             content = file.read().lower()
#             words = content.split()
#             frequency = {}
#             for word in words:
#                 if word in frequency:
#                     frequency[word] +=1
#                 else:
#                     frequency[word] = 1
#             print("word frequencies")
#             for key,value in frequency.items():
#                 print(key,":",value)
#             maximum = max(frequency,key=frequency.get)
#             print("most repeated word",maximum)
#         except FileNotFoundError as e:
#           print("file not found",e)
# obj = wordanalyzer()
# obj.analyzer()




''''''
#login aunthentication system
#a company wants to store user credentials
#write a program:
#1.register users into users.txt
#2.login using username and password
#3.validate the credentials from file
#4.handle invalid login attempts



# class LoginSystem:

#     def register(self):
#         try:
#             username = input("Enter the username: ")
#             password = input("Enter the password: ")

#             with open("users.txt", "a") as file:
#                 file.write(username + " " + password + "\n")

#             print("Registration successful")

#         except Exception as e:
#             print("Error:", e)

#     def login(self):
#         try:
#             username = input("Enter username: ")
#             password = input("Enter the password: ")

#             found = False

#             with open("users.txt", "r") as file:
#                 for line in file:
#                     u, p = line.strip().split()

#                     if username == u and password == p:
#                         found = True
#                         break

#             if found:
#                 print("Login successful")
#             else:
#                 print("Invalid credentials")

#         except FileNotFoundError:
#             print("users.txt file not found")

#         except Exception as e:
#             print("Error:", e)


# obj = LoginSystem()

# obj.register()
# obj.login()


''''''
#a company stores server logs in a file:
#write a python program:
#1.read log.txt
#count:
#total lines
#error messages
#warning messages
#info messages
#display analysis report
#log format:
#info server started
#error datbase detailed
#

# class loganalyzer:
#     def analyze_logs(self):
#         try:
#             with open("logs.txt", "r") as file:
#                lines = file.readlines()




class StoreLogData:

    def read_logs(self):
        try:
            total_lines = 0
            error_count = 0
            warning_count = 0
            info_count = 0

            with open("users.txt", "r") as file:
                for line in file:
                    total_lines += 1
                    line = line.lower()

                    if "error" in line:
                        error_count += 1
                    elif "warning" in line:
                        warning_count += 1
                    elif "info" in line:
                        info_count += 1

            print("\n--- Log Analysis Report ---")
            print("Total lines:", len(line))
            print(error_count)
            print(warning_count)
            print(info_count)

        except FileNotFoundError:
            print("users.txt file not found")

        except Exception as e:
            print(e)


obj = StoreLogData()
obj.read_logs()
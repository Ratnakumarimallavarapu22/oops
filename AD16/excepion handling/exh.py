''''''
#error:an error is a problem in the program causing abnormal termination
#1.syntax error
#2.run time errors

#--> occurs executing the program
#example:
a = 10
b = 0
#c = a/b       #-->ZeroDivisionError

#3.logical errors:
#program runs but gives wrong output
#example:
print(2*(3+5))
#what is exception handling is a mechanism to handling run time errors gracefully without stopping the program
#without exception:
#1.program crashes
#2.poor user exeperiance
#3.data loss possible

#with excepion:
#1.program will execute normally
#


''''''
#lets write our first program:
#try:
num = int(input("enter a number:"))
print(10/num)
#except:
print("some error occured")
#risky code will be inside try
#if exception occurs -> except 
#above is not agood practice
#difficult to debug
#try:



#commonpython exceptions:
#1.zero divisionerror  --->divide with 0
#2.valueerror -->invalid input
#3.type error -->wrong datatype
#4.indexerror -->invalid index
#5.key error -->invalid dictionarykey
#6.filenot found error -->file missing
#7.atribute error -->invalid attribute
#8.name error -->variable is not defined

#example:
#try:
list = [10,20,30]
index = int(input("enter the index:"))
#print(list[index])

#except IndexError:
print("index out of range")
#except ValueError:
print("please enter integer")
#else:
#print("no exception occured")

#else:if no exception occurs
#try:
#Code
#except:
# handling
#else:
#succes block


#another example:
try:
    num = int(input("enter number:"))
    result = 100/num
except ZeroDivisionError:
    print("zero")
else:
    print(result)

#finally
''''''
#finaaly block executes alaways used for:
#1.closing files
#2.closing database connections
#3.cleanup activities
#try:
#Code
#except:
# handling
#else:
#succes block


''''''
#raise:used to manually
#generate exceptions
age = int(input("enter the age"))
if age<18:
    raise ValueError("age should be 18 or greater")
print("eligible")
     
#why custom exception:


''''''
#bank application:
class insufficientbalance(Exception):
    pass
balance = 5000
withdraw = int(input("enter the input"))
if withdraw > balance:
    raise insufficientbalance("not enough balance")
print("withdraw successful")

#task:write a custom exception on your own
#exception with oops concept
#exception are mostly used with methods
#student result system
class student:
    def __init__(self,marks):
        self.marks = marks
    def calculate_result(self):
        try:
            average = sum(self.marks)/len(self.marks)
            print(average)
        except ZeroDivisionError as e:
            print("error:",e)


#generic exception:
try:
    print(10/0)
except Exception as e:
    print(e)







''''''
#accept account balance and withdrawl amount
#raise exception if:
#1.withdrawl amount is -ve
#2.withdrawl amount exceeds balance
#3.withdrawl amount exceeds daily
#limit of 25000
#4.display remaining balance
#

class WithdrawalError(Exception):
    pass

balance = float(input("Enter account balance: "))
withdrawal = float(input("Enter withdrawal amount: "))

try:
    # 1. Withdrawal amount is negative
    if withdrawal < 0:
        raise WithdrawalError("Withdrawal amount cannot be negative.")

    # 2. Withdrawal amount exceeds balance
    if withdrawal > balance:
        raise WithdrawalError("Insufficient balance.")

    # 3. Withdrawal amount exceeds daily limit
    if withdrawal > 25000:
        raise WithdrawalError("Withdrawal amount exceeds daily limit of 25000.")

    # 4. Display remaining balance
    balance -= withdrawal
    print("Withdrawal successful.")
    print("Remaining balance:", balance)

except WithdrawalError as e:
    print("Error:", e)

                   

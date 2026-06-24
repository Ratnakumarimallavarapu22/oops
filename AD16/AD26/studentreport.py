import os
import statistics

class filenotfoundcustomerror(Exception):
    pass
def calculate_average(marks):
    return statistics.mean(marks)
def highest_mark(marks):
    return max(marks)
def lowest_mark(marks):
    return min(marks)
filename = "marks.txt"
if not os.path.exists(filename):
    raise filenotfoundcustomerror("file does not exist")

with open(filename,"r")as file:
    data = file.read()
print(data)   
marks = list(map(int,data.split()))
print("average:",calculate_average(marks))
print("highest:",highest_mark(marks))
print("lowest:",lowest_mark(marks))
    
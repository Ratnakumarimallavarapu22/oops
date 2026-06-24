import csv
with open("students.csv","w",newline="")as file:
    writter = csv.writer(file)
    writter.writerow(["name","age","branch"])
    writter.writerow(["nandini","20","cse"])
    writter.writerow(["raghu","23","cse"])
print("students.csv file successfully created")
#read csv
with open("students.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
# #binary file handling
# file = open("image.jpeg","rb")
# data = file.read()
# print(data)
# file.close()


# #task:1
# #count words in a file
# with open("data.txt","r")as file:
#     content = file.read()
#     words = len(content.split())
#     print(words)


# #task2:count the lines in a file
# lines = len(file.readlines())
# print(lines)
#important very
#task3:search a word in a file
word  = input("enter the word")
with open("data.txt","r")as file:
    content = file.read()
    if word in content:
        print("word found")
    else:
        print("No word")
#task4:copy one file to another
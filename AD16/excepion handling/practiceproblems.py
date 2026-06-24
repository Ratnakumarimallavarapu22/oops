''''''
#a university wants to automate student result processing
#the program should acept:
#1.marks of 5 subjects
#2.raise exception
#if
#1.marks are negutive
#2.marks exceed 100
#3.non_numeric input
#4.calculate average and grade 
#rules:
#avg >=75 ->distinction
#avg >=60 ->first class
#avg >=40 ->pass

class student:
    def __init__(self):
        self.marks = []
    def input_marks(self):
        try:
            for i in range(5):
                mark = int(input(f"enter subject {i+1}marks"))
                if mark < 0 or mark > 100:
                  raise IndentationError("marks should be btw 0 and 100")
            
                self.marks.append(mark)
                average = sum(self.marks)/5
                print("average:",average)
                if average >= 75:
                  print("distinction")
                elif average >= 60:
                  print("first class")
                elif average >=40:
                  print("pass")
                else:
                 print("fail")
        except ValueError:
            print("only numerics are allowwed")
        except IndentationError as e:
            print(e)
obj = student()
obj.input_marks()



'''''' 
#problem2:



''''''
#a company wants to create a file analyzer tools
#the program
#1.accept filename from user handle:
#1.file not found
#2.permission denied
#3.empty file
#display:
#number of lines
#
#
# n = int(input("enter the number: "))
# count = 0
# for i in range(1,n + 1):
#     if i % 3 == 0 and i % 5 == 0:
#         count = count + 1
# print("count:", count)






''''''


#question1:
def productivity_report(activities):
    count = {}
    #traverse each activity
    for activity in activities:
        #john:login -->name = john
        #task = login
        name,task = activity.split()
        name = name.lower()
        #check if employee
        #already exists in dict
        if name in count:
            count[name] +=1
        else:
            #add a new employee with count 1
            count[name] = 1
    employees = list(count.items())
#sort alphabatically by name
def sort_by_name(item):
    #(john,2)  -->tuple format
    #0 1
    return item[0]
    employees.sort(key =sort_by_name)
#sort by task count
def sort_by_name(item):
    return item[1]
    employee.sort(key =sort_by_count,reverse = True)
#input section 
n = int(input())
#list to store activities
activities = []
for i in range(n):
    activity = input()
    activities.append(activity)
productivity_report(activities)


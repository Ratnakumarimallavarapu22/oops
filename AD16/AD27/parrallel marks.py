import threading
def evaluate_student(name, math, physics, chemistry):
    total = math + physics + chemistry
    average = total / 3
    if average >= 40:
        result = "pass"
    else:
        result = "fail"
    print(f"{name}: total = {total}, result = {result}")
n = int(input())
threads = []
for i in range(n):
    data = input().split()
    name = data[0]
    math = int(data[1])
    physics = int(data[2])
    chemistry = int(data[3])
    t = threading.Thread(target=evaluate_student,args=(name,math,physics,chemistry))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
print("all evaluate_student completed")
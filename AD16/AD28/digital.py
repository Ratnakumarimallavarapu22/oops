n = int(input())
balance = 0
suspicious = False
for i in range(n):
    transaction = int(input())
    balance += transaction
    if balance < 0:
        suspicious = True
if suspicious:
    print("yes")
else:
    print("no")
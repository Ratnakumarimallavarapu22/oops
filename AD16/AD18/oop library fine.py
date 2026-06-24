t = int(input())

for _ in range(t):
    d = int(input())
    if d <= 5:
        fine = d * 2
    elif d <= 10:
        fine = 5 * 2 + (d - 5) * 5
    else:
        fine = 5 * 2 + 5 * 5 +(d - 10) * 10
        print(fine)
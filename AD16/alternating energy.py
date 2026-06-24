t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    b = []

    for i in range(n):
        if i % 2 == 0:
            b.append(a[i])
        else:
            b.append(-a[i])

    curr = b[0]
    ans = b[0]

    for i in range(1, n):
        curr = max(b[i], curr + b[i])
        ans = max(ans, curr)

    print(ans)
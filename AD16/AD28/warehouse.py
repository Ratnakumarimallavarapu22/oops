n = int(input())
products = set()
for _ in range(n):
    x = int(input())
    if x > 0:
        products.add(x)
    else:
        products.discard(-x)
print(len(products))
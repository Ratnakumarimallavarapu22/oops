n = int(input())
arr = list(map(int, input().split()))
limit = int(input())
left = 0
current_sum = 0
max_count = 0
for right in range(n):
    current_sum += arr[right]
    while current_sum > limit:
        current_sum -= arr[left]
        left += 1
    max_count = max(max_count, right - left + 1)
print(max_count)
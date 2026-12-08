import heapq

n = int(input())
arr = []
for i in range(n):
    arr.append(int(input()))

heapq.heapify(arr)
answer = 0

while len(arr) > 1:
    total = 0
    a = heapq.heappop(arr)
    b = heapq.heappop(arr)
    total = a + b
    answer += total
    heapq.heappush(arr, total)
print(answer)

# 매번 제일 작은 두 수를 정렬
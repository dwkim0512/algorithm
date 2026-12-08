n = int(input())
meetings = []
for i in range(n):
    s, e = map(int,input().split())
    meetings.append((e,s))
meetings.sort()
count = 0
end_time = 0
for e, s in meetings:
    if s >= end_time:
        count += 1
        end_time = e
print(count)
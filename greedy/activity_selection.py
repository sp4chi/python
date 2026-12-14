intervals = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11)]
intervals.sort(key=lambda x: x[1])
print(intervals)

ans = []

prev = 0
for s, e in intervals:
    if s >= prev:
        # print(f"prev: {prev}, end: {e}")
        prev = e
        ans.append((s, e))

print(ans)

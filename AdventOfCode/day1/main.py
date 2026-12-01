from collections import defaultdict
import heapq

with open("input.txt", "r", encoding="utf-8") as file:
    lines = [int(line.rstrip("\n")) for line in file]

counts = defaultdict(int)

for num in lines:
  counts[num] += 1

pq = []

for key, value in counts.items():
   heapq.heappush(pq, (-value, key))

first = heapq.heappop(pq)[1]
second = heapq.heappop(pq)[1]
third = heapq.heappop(pq)[1]

print(first*second*third)

pq2 = []

for key, value in counts.items():
   heapq.heappush(pq2, (value, key))

first = heapq.heappop(pq2)[1]
second = heapq.heappop(pq2)[1]
third = heapq.heappop(pq2)[1]

print(first*second*third)
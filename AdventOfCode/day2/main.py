from typing import Counter


with open("input.txt", "r", encoding="utf-8") as file:
  line = file.readline().rstrip("\n")

pattern = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5,
}
distance = 0

for c in line:
  if distance % 6 < pattern[c]: # before
    distance += pattern[c] - (distance % 6)
  elif distance % 6 >= pattern[c]:
    distance += 6 - (distance % 6) + pattern[c]

print(distance)

counts = Counter(line)

print(6*counts['r'] + 6*(counts['v']-1) + 5 + 6*(counts['b']-1) + 5 + 6*(counts['g']-1) + 5 + 6*(counts['y']-1) + 5 + 6*(counts['o'])-1)

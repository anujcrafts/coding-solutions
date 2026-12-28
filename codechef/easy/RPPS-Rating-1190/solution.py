# cook your dish here
from collections import Counter

s = input().strip()

# Count all adjacent 2-character pairs
pairs = Counter(s[i:i+2] for i in range(len(s) - 1))

# Count how many distinct pairs appear at least twice
repeating = sum(1 for count in pairs.values() if count >= 2)

print(repeating)

import sys
import re
import math
io = sys.stdin
lines = []
for line in io:
    lines.append(line.strip())

line = lines[0]

my_dict = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6,
}

my_sum = my_dict[line[0]] - 1
if my_sum == 0:
    my_sum = 6

for i in range(1, len(line)):
    diff = my_dict[line[i]] - my_dict[line[i-1]]
    if diff <= 0:
        diff += 6
    my_sum += diff

print(my_sum)
print(len(line) * 6 - 5)
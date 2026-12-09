import sys
import re
import math
io = sys.stdin
lines = []
for line in io:
    lines.append(int(line.strip()))

id_dict = {}

for line in lines:
    if line in id_dict:
        id_dict[line] += 1
    else:
        id_dict[line] = 1

res = [k for k, _ in sorted([(k, v) for k, v in id_dict.items()], key = lambda x: x[1], reverse = True)]

print(math.prod(res[:3]))
print(math.prod(res[-3:]))

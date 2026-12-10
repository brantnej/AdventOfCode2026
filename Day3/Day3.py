import sys
import re
import math
io = sys.stdin
lines = []
for line in io:
    lines.append(line.strip())

res = 0

def in_bounds(i, j):
    return (i >= 0 and j >= 0 and i < len(lines) and j < len(lines[i]))

for i in range(len(lines)):
    for j in range(len(lines[i])):
        if (lines[i][j] == '#'):
            for k in range(j + 1, len(lines[i])):
                if (lines[i][k] == '#' and i + k - j < len(lines)):
                    if (lines[i+k-j][j] == '#' and lines[i+k-j][k] == '#'):
                        res += 1

print(res)

for i in range(len(lines)):
    for j in range(len(lines[i])):
        if (lines[i][j] == '#'):
            for i2 in range(i+1, len(lines)):
                for j2 in range(len(lines[i2])):
                    if (lines[i2][j2] == '#' and j2 != j):
                        rise = i2 - i
                        run = j2-j
                        if (rise == run and j2 > j) or rise > abs(run):
                            continue
                        required_i1 = i + abs(run)
                        required_j1 = j + rise if run < 0 else j - rise 
                        required_i2 = i2 + abs(run)
                        required_j2 = j2 + rise if run < 0 else j2 - rise 
                        if (in_bounds(required_i1, required_j1) and in_bounds(required_i2, required_j2) and lines[required_i1][required_j1] == '#' and lines[required_i2][required_j2] == '#'):
                            # print (f"i,j: {i},{j}\ti2,j2: {i2},{j2}\t required_i1,required_i2: {required_i1},{required_i2}\t required_j1, required_j2: {required_j1},{required_j2}")
                            res += 1 

print(res)
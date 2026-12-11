import sys
import re
import math
import textwrap
io = sys.stdin
lines = []
for line in io:
    lines.append(line.strip())

def check_candidate(substrings, length):
    candidate = substrings[0]
    for i in range(1, len(substrings)):
        for j in range(min(len(candidate), len(substrings[i]))):
            if (candidate[j] == '?' and substrings[i][j] != '?'):
                candidate[j] = substrings[i][j]
            elif (candidate[j] != '?' and substrings[i][j] != '?' and substrings[i][j] != candidate[j]):
                return False
    return True

sum = 0
for line in lines:
    short_circuit_set = set()
    for a in line:
        short_circuit_set.add(a)

    if (len(short_circuit_set) == 1) or (len(short_circuit_set) == 2 and '?' in short_circuit_set):
        sum += 1
        continue

    min_length = len(short_circuit_set) - (1 if ('?' in short_circuit_set) else 0)

    found = False
    for length in range(min_length, len(line)):
        substrings = [list(s) for s in textwrap.wrap(line, length)] 
        if (check_candidate(substrings, length)):
            sum += length
            found = True
            break

    if (not found):
        sum += len(line)

print(sum)        

barcode = "".join(lines)
for length in range(6, len(barcode)):
    substrings = [list(s) for s in textwrap.wrap(barcode, length)] 
    if (check_candidate(substrings, length)):
        print(length)
        break
import sys
import math

file1 = sys.argv[1]
file2 = sys.argv[2]

f = open(file1, 'r')
x0, y0 = map(float, f.readline().split())
a, b = map(float, f.readline().split())
f.close()

f = open(file2, 'r')
lines = f.readlines()
f.close()

for line in lines:
    if line.strip():
        x, y = map(float, line.split())
        val = ((x - x0)**2) / (a**2) + ((y - y0)**2) / (b**2)
        
        if abs(val - 1) < 0.0000001:
            print(0)
        elif val < 1:
            print(1)
        else:
            print(2)
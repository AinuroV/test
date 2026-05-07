import sys

file = sys.argv[1]
f = open(file, 'r')
nums = []
for line in f:
    if line.strip():
        nums.append(int(line))
f.close()

min_num = min(nums)
max_num = max(nums)

best = None

for target in range(min_num, max_num + 1):
    moves = 0
    for num in nums:
        moves = moves + abs(num - target)
    if moves <= 20:
        if best is None or moves < best:
            best = moves

if best is None:
    print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
else:
    print(best)
import time

start_time = time.time()

with open('input.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]

print(sum(int(line) // 3 - 2 for line in lines))
print(time.time() - start_time)

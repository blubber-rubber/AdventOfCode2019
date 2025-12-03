import time

start_time = time.time()

with open('input.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]

total_fuel = 0
for line in lines:
    mass = int(line)
    fuel = mass // 3 - 2

    while fuel > 0:
        total_fuel += fuel
        mass = fuel
        fuel = mass // 3 - 2

print(total_fuel)
print(time.time() - start_time)

import time
from opcodes import get_operation
from itertools import product

start_time = time.time()

with open('input.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]

og_tape = [int(i) for i in lines[0].split(',')]

current_pos = 0

for i1, i2 in product(range(100), repeat=2):
    tape = og_tape.copy()
    tape[1] = i1
    tape[2] = i2

    current_pos = 0
    while current_pos is not None:
        current_pos = get_operation(tape[current_pos])(current_pos, tape)

    if tape[0] == 19690720:
        break

print(100 * i1 + i2)
print(time.time() - start_time)

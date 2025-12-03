import time
from opcodes import get_operation

start_time = time.time()

with open('input.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]

tape = [int(i) for i in lines[0].split(',')]
tape[1] = 12
tape[2] = 2

current_pos = 0

while current_pos is not None:
    current_pos = get_operation(tape[current_pos])(current_pos, tape)

print(tape[0])

print(time.time() - start_time)

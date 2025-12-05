import time

start_time = time.time()

with open('input.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]

wires = []

dirs = {'L': (-1, 0),
        'R': (1, 0),
        'U': (0, 1),
        'D': (0, -1),
        }

for line in lines:
    x, y = 0, 0
    points = [(x, y, 0)]
    tot_dist = 0
    for instr in line.split(','):
        direction = instr[0]
        dist = int(instr[1:])
        tot_dist += dist
        dx, dy = dirs[direction]
        x, y = x + dist * dx, y + dist * dy
        points.append((x, y, tot_dist))

    wires.append(points)

wire1, wire2 = wires


def intersect_vertical_horizontal(vert, hor, intersections):
    a1, a2 = sorted(vert, key=lambda x: x[1])
    b1, b2 = sorted(hor, key=lambda x: x[0])

    if a1[1] <= b1[1] <= a2[1] and b1[0] <= a1[0] <= b2[0]:
        x, y = a1[0], b1[1]

        dx = abs(x - hor[0][0]) + hor[0][2]
        dy = abs(y - vert[0][1]) + vert[0][2]
        intersections.append((x, y, dx + dy))


intersections = []
for a1, a2 in zip(wire1, wire1[1:]):

    for b1, b2 in zip(wire2, wire2[1:]):
        if a1[0] == a2[0] and b1[1] == b2[1]:  # Vertical horizontal
            intersect_vertical_horizontal((a1, a2), (b1, b2), intersections)
        elif a1[1] == a2[1] and b1[0] == b2[0]:  # Horizontal vertical
            intersect_vertical_horizontal((b1, b2), (a1, a2), intersections)

print(len(wire1)*len(wire2))
print(len(intersections))
print(min(d for x, y, d in intersections))
print(time.time() - start_time)

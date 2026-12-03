def solve_day_two_part_one():
    f = open("inputs/day-two-input.txt", "r")

    program_i = 0
    waypoints_i = 0
    distance = 0

    waypoints = ["r", "o", "y", "g", "b", "v"]

    for line in f:
        line = line.strip()
        while program_i < len(line):
            one_ahead_idx = (waypoints_i + 1) % len(waypoints)
            if (line[program_i] == waypoints[one_ahead_idx]):
                program_i += 1

            waypoints_i += 1
            waypoints_i = waypoints_i % len(waypoints)
            distance += 1 
            
    f.close()

    return distance

print(solve_day_two_part_one())
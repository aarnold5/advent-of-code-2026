def solve_day_three_part_one():
    f = open("inputs/day-three-input.txt", "r")

    grid = []
    for line in f:
        line = line.strip()
        row = []
        for c in line:
            row.append(c)
        grid.append(row)
        
    f.close()

    for row in grid:
        print(row, "\n")

    num_squares = 0
    locations = set()

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if (grid[y][x]) == "#":
                locations.add((x,y))

    for (x,y) in locations:
        for dist in range(1, max(len(grid), len(grid[0]))):
            up_right = (x+dist,y)
            down_right = (x+dist,y+dist)
            down_left = (x,y+dist)

            if (up_right in locations and down_left in locations and down_right in locations):
                num_squares += 1

    return num_squares


print(solve_day_three_part_one())
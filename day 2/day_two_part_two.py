from day_two_part_one import solve_day_two_part_one

def solve_day_two_part_two():
    f = open("inputs/day-two-input.txt", "r")

    freq = {}

    for line in f:
        line = line.strip()
        for letter in line:
            if letter in freq:
                freq[letter] += 1
            else:
                freq[letter] = 1
            
    f.close()

    waypoints = ["r", "o", "y", "g", "b", "v"]

    waypoints_idxs = {}
    for i in range(len(waypoints)):
        waypoints_idxs[waypoints[i]] = i

    preferredOrder = ["r", "v", "b", "g", "y", "o"]

    newString = ""
    for letter in preferredOrder:
        if letter in freq:
            newString += letter * freq[letter]

    return solve_day_two_part_one(newString)

print(solve_day_two_part_two())
def solve_day_one_part_two():
    f = open("inputs/day-one-input.txt", "r")

    freq_dict = {}

    for line in f:
        num = int(line.strip())
        if num in freq_dict:
            freq_dict[num] += 1
        else:
            freq_dict[num] = 1

    f.close()

    sorted_dict = dict(sorted(freq_dict.items(), key=lambda item: item[1], reverse=True))
    prod = 1
    for i in range(3):
        prod *= sorted_dict.popitem()[0]
    return prod

print(str(solve_day_one_part_two()))
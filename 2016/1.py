def move_elevator(s, floor):
    if s == "(":
        floor += 1
    
    if s == ")":
        floor -= 1

    return floor


with open("input.txt") as f:
    for line in f.readlines():

        # Part 1
        floor = 0

        for s in line:
            floor = move_elevator(s, floor)       

        print(floor)


        # Part 2
        floor = 0

        for i, v in enumerate(line):
            if floor == -1:
                print(i)
                break

            floor = move_elevator(v, floor)
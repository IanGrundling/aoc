# Part 1
with open("input.txt") as f:
    houses = {
        "0": {
            "x": 0,
            "y": 0
        }
    }

    location = {
        "x": 0,
        "y": 0
    }

    for line in f.readlines():
        for index, direction in enumerate(line):
            if direction == ">":
                location["x"] += 1
            if direction == "<":
                location["x"] -= 1
            if direction == "^":
                location["y"] += 1
            if direction == "v":
                location["y"] -= 1

            if location not in houses.values():
                houses[str(index+1)] = location.copy()

    print(len(houses))


# Part 2
with open("input.txt") as f:
    turn = "santa"

    houses = {
        "0": {
            "x": 0,
            "y": 0
        }
    }

    santa_location = {
        "x": 0,
        "y": 0
    }

    robo_santa_location = {
        "x": 0,
        "y": 0
    }

    for line in f.readlines():
        for index, direction in enumerate(line):
            turn = "santa" if index % 2 == 0 else "robo_santa"

            match turn:
                case "santa":
                    if direction == ">":
                        santa_location["x"] += 1
                    if direction == "<":
                        santa_location["x"] -= 1
                    if direction == "^":
                        santa_location["y"] += 1
                    if direction == "v":
                        santa_location["y"] -= 1

                    if santa_location not in houses.values():
                        houses[str(index+1)] = santa_location.copy()

                case "robo_santa":
                    if direction == ">":
                        robo_santa_location["x"] += 1
                    if direction == "<":
                        robo_santa_location["x"] -= 1
                    if direction == "^":
                        robo_santa_location["y"] += 1
                    if direction == "v":
                        robo_santa_location["y"] -= 1
                    
                    if robo_santa_location not in houses.values():
                        houses[str(index+1)] = robo_santa_location.copy()

    print(len(houses))
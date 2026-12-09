# Part 1
with open("input.txt") as f:
    vowels = "aeiou"
    cannot_contain = ["ab", "cd", "pq", "xy"]

    num_of_vowels = 0
    double_letters = 0
    letters_not_allowed = 0
    nice = 0

    for line in f.readlines():
        if line.find(cannot_contain[0]) != -1 or line.find(cannot_contain[1]) != -1 or line.find(cannot_contain[2]) != -1 or line.find(cannot_contain[3]) != -1:
            letters_not_allowed += 1

        for index, letter in enumerate(line.replace("\n", "", count=-1)):
            if letter in vowels:
                num_of_vowels += 1

            if line.find(str(letter)+str(letter), index, index + 2) != -1:
                double_letters += 1
                
            if index == len(line) - 2:
                if num_of_vowels >= 3 and double_letters >= 1 and letters_not_allowed == 0:
                    nice += 1
                
                num_of_vowels = 0
                double_letters = 0
                letters_not_allowed = 0

    print(nice)

# Part 2
with open("input.txt") as f:
    nice = 0

    for line in f.readlines():
        line = line.strip()

        first_seen = {}
        has_pair_twice = False
        has_repeat_gap = False

        for index in range(len(line) - 1):
            pair = line[index: index + 2]

            if pair in first_seen:
                if index - first_seen[pair] >= 2:
                    has_pair_twice = True
            else:
                first_seen[pair] = index

            if index + 2 < len(line) and line[index] == line[index + 2]:
                has_repeat_gap = True

        if has_pair_twice and has_repeat_gap:
            nice += 1

    print(nice)
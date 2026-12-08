def required_wrapping_paper_calc(l, w, h):
    s1 = int(l)*int(w)
    s2 = int(w)*int(h)
    s3 = int(h)*int(l)
    smin = min(s1, s2, s3)

    return ((2*s1) + (2*s2) + (2*s3) + smin)


def required_ribbon_length_calc(l, w, h):
    l_int = int(l)
    w_int = int(w)
    h_int = int(h)

    p1 = l_int + l_int + w_int + w_int
    p2 = w_int + w_int + h_int + h_int
    p3 = h_int + h_int + l_int + l_int

    perimeters = [p1, p2, p3]

    sorted_perimeters = sorted(perimeters)

    bow = l_int * w_int * h_int

    return sorted_perimeters[0] + bow


with open("input.txt") as f:
    wrapping_total = 0
    ribbon_total = 0

    for line in f.readlines():
        
        # Part 1
        l, w, h = line.replace("\n", "").split("x")

        wrapping_total += required_wrapping_paper_calc(l, w, h)

        # Part 2
        ribbon_total += required_ribbon_length_calc(l, w, h)

    print(wrapping_total)
    print(ribbon_total)
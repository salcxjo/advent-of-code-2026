def find_middle(dicts):
    corners = []
    for elem in dicts:
        if dicts[elem][0] == 2:
            corners.append(elem)
    while :

    return middle


if __name__ == '__main__':
    dicts = dict()
    with open("puzzle_input", "r", encoding="utf-8") as file:
        for raw_line in file:
            line = int(raw_line.rstrip("\n"))
            elem = line.split("-")
            dicts[int(elem[0])] = [len.elem[1], elem[1].split(",")]
    print(find_middle(dicts))
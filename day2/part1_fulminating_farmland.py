string_dict = {"r": 0, "o": 1, "y":2, "g":3, "b":4, "v":5}


def find_distance(character: str, pos: str):
    if string_dict[character] > string_dict[pos]: return (string_dict[character] - string_dict[pos])
    elif string_dict[character] < string_dict[pos]: return 6+(string_dict[character] - string_dict[pos])
    else: return 6
def total_distance(content: str) -> int:
    total = 0
    pos = "r"
    for char in content:
        dist = find_distance(char, pos)
        total += dist
        pos = char
    return total

if __name__ == '__main__':

    with open("puzzle_input", "r", encoding="utf-8") as f:
        content = f.read()
    print(total_distance(content))
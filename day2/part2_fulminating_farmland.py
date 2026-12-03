string_dict = {"r": 0, "o": 1, "y":2, "g":3, "b":4, "v":5}
def rearrange(content):
    dict = {}
    for char in content:
        if char in dict:
            dict[char] = dict[char] + 1
        else: dict[char] = 1
    total =(
            (dict["r"] if "r" in dict else 0) * 6 +
            (dict["v"] if "v" in dict else 0) * 6 +
            (dict["b"] if "b" in dict else 0) * 6 +
            (dict["g"] if "g" in dict else 0) * 6 +
            (dict["y"] if "y" in dict else 0) * 6 +
            (dict["o"] if "o" in dict else 0) * 6) - 5
    return total


if __name__ == '__main__':

    with open("puzzle_input", "r", encoding="utf-8") as f:
        content = f.read()
    print(rearrange(content))
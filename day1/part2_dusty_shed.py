'''
Building on my terrible code lol
'''


def main():
    num_dict = {}
    highest = [0, 99999]
    second_highest = [0,99999]
    third_highest = [0,99999]
    with open("puzzle_input", "r", encoding="utf-8") as file:
        for raw_line in file:
            line = int(raw_line.rstrip("\n"))
            if line in num_dict:
                current = num_dict[line]
                num_dict[line] = current + 1
            else:
                num_dict[line] = 1
    for key in num_dict:
        if int(num_dict[key]) < highest[1]:
            third_highest[0], third_highest[1] = second_highest[0], second_highest[1]
            second_highest[0], second_highest[1] = highest[0], highest[1]
            highest[0], highest[1] = int(key), int(num_dict[key])
        elif num_dict[key] < second_highest[1]:
            third_highest[0], third_highest[1] = second_highest[0], second_highest[1]
            second_highest[0], second_highest[1] = int(key), int(num_dict[key])
        elif num_dict[key] < third_highest[1]:
            third_highest[0], third_highest[1] = int(key), int(num_dict[key])
    return highest[0] * second_highest[0] * third_highest[0]


if __name__ == '__main__':
    print(main())
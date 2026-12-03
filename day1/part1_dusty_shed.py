def main():
    num_dict = {}
    highest = [0, 0]
    second_highest = [0,0]
    third_highest = [0,0]
    with open("puzzle_input", "r", encoding="utf-8") as file:
        for line in file:
            if line in num_dict:
                #print(num_dict[line], line)
                current = num_dict[line]
                num_dict[line] = current + 1
            else:
                num_dict[line] = 1
    for key in num_dict:
        print(key, num_dict[key])
        print(highest[0], second_highest[0], third_highest[0])
        print(highest[1] , second_highest[1] , third_highest[1])
        if int(num_dict[key]) > highest[1]:
            third_highest[0], third_highest[1] = second_highest[0], second_highest[1]
            second_highest[0], second_highest[1] = highest[0], highest[1]
            highest[0], highest[1] = int(key), int(num_dict[key])
        elif num_dict[key] > second_highest[1]:
            third_highest[0], third_highest[1] = second_highest[0], second_highest[1]
            highest[0], highest[1] = int(key), int(num_dict[key])
        elif num_dict[key] > third_highest[1]:
            highest[0], highest[1] = int(key), int(num_dict[key])
    return highest[0] * second_highest[0] * third_highest[0]


if __name__ == '__main__':
    print(main())
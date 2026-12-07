from collections import deque

MAP_DIM = 141

def squares(content):
    running = 0
    square = deque()
    for i in range(MAP_DIM):
        for j in range(MAP_DIM):
            if content[j][i] == "#": square.append((j, i))
    for x, y in square:
        for j in range(y+1, MAP_DIM):
            for i in range(x+1, MAP_DIM):
                if (i, j) in square:
                    if (x, y+(i-x)) in square:
                        if (i, y+(i-x)) in square:
                            running += 1
    return running



if __name__ == '__main__':

    with open("puzzle_input", "r", encoding="utf-8") as f:
        content = f.read().splitlines()
    print(squares(content))

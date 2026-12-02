######################################################day 2############################################################

#####################################################part 1############################################################
from pathlib import Path

def p1():
    pattern = "roygbv"
    path = Path(__file__).parent.parent / 'inputs' / 'input2'
    with open(path, 'r') as file:
        for prog in file:
            prog = prog.strip()
            print(prog)

    distance = 0
    pos = 0

    for waypoint in prog:
        if pos == len(pattern) - 1:
            pos = 0
        else:
            pos += 1
        distance += 1
        print(waypoint)
        while True:
            print(pattern[pos])
            if pattern[pos] == waypoint:
                break
            else:
                pos += 1
                distance += 1
            if pos == len(pattern):
                pos = 0
            
    print(distance)

p1()

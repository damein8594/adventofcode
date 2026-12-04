######################################################day 2############################################################

#####################################################part 1############################################################
from pathlib import Path

from shapely import distance

def loop(prog):
        pattern = "roygbvroygbv"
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
            
        return distance

def p1():
    
    path = Path(__file__).parent.parent / 'inputs' / 'input2'
    with open(path, 'r') as file:
        for prog in file:
            prog = prog.strip()
            print(prog)

    distance = loop(prog)
    print(distance)


#####################################################part 1############################################################

def p2():
    path = Path(__file__).parent.parent / 'inputs' / 'input2'
    with open(path, 'r') as file:
        for prog in file:
            prog = prog.strip()
            print(prog)

    colours = {}
    for i in prog:
        if i in colours:
            colours[i] += 1
        else:
            colours[i] = 1

    print(colours)
    difference = 0
    distance = 1
    prog = ""
    for letter in "rvgbyo":
        if letter in colours:
            a = colours.get(letter, 0)
            prog += letter * a

    distance = loop(prog)

    print(distance)
p2()


'''
roygbv

r v g y o

'''


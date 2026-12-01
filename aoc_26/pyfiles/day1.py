######################################################day 1############################################################

#####################################################part 1############################################################
from pathlib import Path

def p1():
    ids = {}
    path = Path(__file__).parent.parent / 'inputs' / 'input1'
    with open(path, 'r') as file:
        for line in file:
            line = line.strip()
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1
            
    ans = 1
    for i in range(3):
        most_common_id = max(ids, key=ids.get)
        print(most_common_id, ids[most_common_id])
        ans *= int(most_common_id)
        ids.pop(most_common_id)

    print (ans)

#####################################################part 2############################################################

def p2():
    ids = {}
    path = Path(__file__).parent.parent / 'inputs' / 'input1'
    with open(path, 'r') as file:
        for line in file:
            line = line.strip()
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1
            
    ans = 1
    for i in range(3):
        least_common_id = min(ids, key=ids.get)
        print(least_common_id, ids[least_common_id])
        ans *= int(least_common_id)
        ids.pop(least_common_id)

    print (ans)

p1()
p2()
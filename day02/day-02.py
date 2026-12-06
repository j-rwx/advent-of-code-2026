

'''
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

roygbv = letters
012345 = indices of said letters

let i = current position ( we start at 0, so red)
next position: letters[r] + 6
total movement: next_pos - i
'''


def solve(s):
    res = 0
    lookup = {}
    lookup['r'] = 0
    lookup['o'] = 1
    lookup['y'] = 2
    lookup['g'] = 3
    lookup['b'] = 4
    lookup['v'] = 5
    
    i = 0
    for nextStep in s:
        nextPos = lookup[nextStep]
        if nextPos <= i:
            nextPos = lookup[nextStep] + 6
        
        moves = nextPos - i
        res += moves
        
        i = lookup[nextStep]
    
    print(res)
        

# examples
solve("roygbv")
solve("vbgyor")
solve("vvvvvv")

file = open("input.txt", "r")
line = file.readline()
solve(line)
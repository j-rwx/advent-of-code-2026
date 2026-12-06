def solve(grid):
    res = 0
    row_length = len(grid)
    col_length = len(grid[0])
    
    for r in range(row_length):
        for c in range(col_length):
            # start at some given coordinate and scan rightwards.
            # if both are == "#", check the bottom pairs existence / equivalence.
            item = grid[r][c] # top left
            
            if item != "#":
                continue
            
            for newC in range(c + 1, col_length):
                sub_item = grid[r][newC] # top right
                
                if sub_item != "#":
                    continue
                
                dist = newC - c
                
                if r + dist >= row_length: #prematurely break as dist will only increase.
                    break
                
                bottom_left = grid[r+dist][c] #bottom left
                bottom_right = grid[r+dist][newC] #bottom right
                
                if bottom_left != "#" or bottom_right != "#":
                    continue
                
                res += 1
    print(res)



file = open("input.txt")

grid = []
while True:
    l = file.readline()
    if not l:
        break
    row = []
    for c in l:
        if c == '\n':
            continue
        row.append(c)
    grid.append(row)
    
solve(grid)
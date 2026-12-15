
from collections import defaultdict, deque

adj_list = defaultdict(set) # [point] -> [list of points connected to]

file = open("input.txt","r")
while True:
    line = file.readline()
    
    if not line:
        break
    line = line.strip()
    
    coords = line.split("-")
    start = coords[0]
    ends = coords[1].split(",")
    
    # construct adjacency list
    
    for e in ends:
        adj_list[start].add(e)
        
# find corners
corners = []

ctr = defaultdict(int) # number = occurence
for start,end in adj_list.items():
    ctr[start] += len(end)
    
    for e in end:
        ctr[e] += 1

for i,v in ctr.items():
    if v != 2:
        continue
    corners.append(i)


# now start mapping the other way around; not just start -> end 
actual_adj_list = defaultdict(set)
for start,ends in adj_list.items():
    for e in ends:
        actual_adj_list[start].add(e)
        actual_adj_list[e].add(start)

    
toVisit = deque(corners)
visited = set(corners)

last_node = None
while toVisit:
    last_node = toVisit.popleft()
    for n in actual_adj_list[last_node]:
        if n not in visited:
            visited.add(n)
            toVisit.append(n)

print(last_node)

from collections import defaultdict





def solve(lst):
    tuples = [(n,freq) for n,freq in lst.items()]
    
    tuples.sort(key = lambda x: x[1])
    
    print(tuples[-1][0] * tuples[-2][0] * tuples[-3][0])
    


lst = defaultdict(int) # (number, frequency)

file = open("input.txt", "r")
while True:
    line = file.readline()
    if not line:
        break
    try:
        toInt = int(line)
        
        lst[toInt] += 1
    except:
        pass

solve(lst)
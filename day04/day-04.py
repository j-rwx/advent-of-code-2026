def min(barcode):
    n = len(barcode)
    
    for p in range(1, n + 1):
        valid = True
        
        for offset in range(p):
            known_colors = {c for c in barcode[offset::p] if c != '?'}
            if len(known_colors) > 1:
                valid = False
                break
                
        if valid:
            return p
            
    return n
  

file = open("input.txt","r")
res = 0
while True:
    line = file.readline()
    
    if not line:
        break
    
    line = line.strip()
    res += min(line)
    
print(res)
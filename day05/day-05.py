import math
file = open("input.txt","r")

line = [b.strip("[ ]") for b in file.readline().split()]

c = []
def combination(sublist):
    if len(sublist) == 3:
        c.append(sublist[::])
        return
        
    for i in range(len(line)):
        sublist.append(line[i])
        combination(sublist)
        sublist.pop()
    return
combination([])

res = 0

seen = {0}

for entry in c:
  val = "0"
  for command in entry:
    if command == "oct":
      val = oct(int(val))[2:]
    elif command == "bksp":
      val = val[:-1] or "0"
    elif command.startswith("*"):
      val = str(int(val) * int(command[1:]))
    elif command.startswith("/"):
      val = str(int(val) // int(command[1:]))
    elif "->" in command:
      a, b = command.split("->")
      val = str(int(val.replace(a, b))) 
    else:
      val = str(int(val + command))
    seen.add(int(val))

res = sum(seen)

print(sorted([x for x in seen]))
print(res)